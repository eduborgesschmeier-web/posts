"""Gera 5.000.000 de internações FICTÍCIAS em 320 hospitais FICTÍCIOS (2022 a 2025).

DADOS FICTÍCIOS: nada aqui vem do SUS, do DataSUS ou de qualquer hospital real.
A simulação planta uma "verdade" conhecida (o efeito de cada hospital no risco de óbito)
para testar se a métrica recupera essa verdade.

Regras escritas na simulação:
- risco de óbito (log-odds) = base + idade + grupo de diagnóstico + urgência + efeito do hospital;
- 20% dos hospitais são "de referência": recebem pacientes mais velhos, diagnósticos mais graves
  e mais urgências; e, de propósito, têm efeito verdadeiro um pouco MELHOR (-0,10 em log-odds);
- cada hospital tem ainda uma inclinação própria de gravidade no perfil de diagnósticos;
- o tamanho dos hospitais varia muito (lognormal), então há hospitais pequenos e ruidosos.

Saídas:
- dados/bruto/internacoes.csv.gz (fora do Git, ~5 milhões de linhas)
- dados/hospitais_verdade.csv (320 linhas: tipo e efeito verdadeiro; só existe porque é simulação)

Uso: PYTHONDONTWRITEBYTECODE=1 python3 -I scripts/gerar_dados.py
"""
import gzip, io, pathlib
import numpy as np
import pandas as pd

SEMENTE = 20261215
N_INTERNACOES = 5_000_000
N_HOSP = 320
R = pathlib.Path(__file__).resolve().parent.parent
rng = np.random.default_rng(SEMENTE)

FAIXAS = ["0-14", "15-29", "30-44", "45-59", "60-69", "70-79", "80+"]
COEF_IDADE = np.array([-0.9, -1.2, -0.7, 0.0, 0.6, 1.1, 1.7])
P_IDADE = {"geral": np.array([.16, .22, .20, .17, .11, .09, .05]),
           "referencia": np.array([.07, .10, .13, .19, .19, .18, .14])}

GRUPOS = ["parto", "cirurgia eletiva", "trauma", "respiratorio", "cardiaco",
          "neoplasia", "AVC", "sepse", "renal", "outros clinicos"]
COEF_DIAG = np.array([-3.2, -1.6, -0.4, 0.2, 0.5, 0.9, 1.1, 1.8, 0.4, -0.2])
P_DIAG = {"geral": np.array([.20, .18, .12, .14, .09, .05, .04, .03, .05, .10]),
          "referencia": np.array([.06, .14, .11, .12, .15, .14, .09, .08, .06, .05])}
P_URG = {"geral": 0.55, "referencia": 0.70}
COEF_URG = 0.9
BASE = -4.3

# hospitais
tipo = np.where(rng.random(N_HOSP) < 0.20, "referencia", "geral")
efeito = rng.normal(0.0, 0.30, N_HOSP) - np.where(tipo == "referencia", 0.10, 0.0)
inclinacao = rng.normal(0.0, 0.45, N_HOSP)          # gravidade própria do perfil de casos
peso = rng.lognormal(0.0, 1.0, N_HOSP) * np.where(tipo == "referencia", 3.0, 1.0)
n_por_hosp = rng.multinomial(N_INTERNACOES, peso / peso.sum())

risco_diag = (COEF_DIAG - COEF_DIAG.mean()) / COEF_DIAG.std()
partes = []
for h in range(N_HOSP):
    n = int(n_por_hosp[h]); t = tipo[h]
    if n == 0:
        continue
    pd_ = P_DIAG[t] * np.exp(inclinacao[h] * risco_diag); pd_ /= pd_.sum()
    idade = rng.choice(7, size=n, p=P_IDADE[t])
    diag = rng.choice(10, size=n, p=pd_)
    urg = (rng.random(n) < P_URG[t]).astype(np.int8)
    logit = BASE + COEF_IDADE[idade] + COEF_DIAG[diag] + COEF_URG * urg + efeito[h]
    obito = (rng.random(n) < 1 / (1 + np.exp(-logit))).astype(np.int8)
    ano = rng.integers(2022, 2026, size=n)
    partes.append(pd.DataFrame({"hospital_id": np.full(n, h + 1, dtype=np.int16), "ano": ano.astype(np.int16),
                                "faixa_etaria": idade.astype(np.int8), "grupo_diag": diag.astype(np.int8),
                                "urgencia": urg, "obito": obito}))
df = pd.concat(partes, ignore_index=True)

(R / "dados" / "bruto").mkdir(parents=True, exist_ok=True)
buf = io.StringIO(); df.to_csv(buf, index=False)
with open(R / "dados" / "bruto" / "internacoes.csv.gz", "wb") as f:      # mtime=0: arquivo idêntico a cada execução
    with gzip.GzipFile(fileobj=f, mode="wb", mtime=0, compresslevel=6) as gz:
        gz.write(buf.getvalue().encode())

pd.DataFrame({"hospital_id": np.arange(1, N_HOSP + 1), "tipo": tipo, "efeito_verdadeiro": efeito.round(6),
              "inclinacao_gravidade": inclinacao.round(6), "internacoes": n_por_hosp}
             ).to_csv(R / "dados" / "hospitais_verdade.csv", index=False)
pd.DataFrame({"codigo": range(7), "faixa_etaria": FAIXAS}).to_csv(R / "dados" / "dim_faixa_etaria.csv", index=False)
pd.DataFrame({"codigo": range(10), "grupo_diag": GRUPOS}).to_csv(R / "dados" / "dim_grupo_diag.csv", index=False)
print(f"internações: {len(df):,} | hospitais com casos: {df.hospital_id.nunique()} | óbitos: {int(df.obito.sum()):,}")
