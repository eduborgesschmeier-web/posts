"""Taxa bruta x taxa ajustada por risco (razão observado/esperado), com a verdade plantada para conferir.

DADOS FICTÍCIOS (ver gerar_dados.py). Lê dados/bruto/internacoes.csv.gz e dados/hospitais_verdade.csv.
Gera resultados/hospitais.csv, resultados/por_tipo.csv, resultados/numeros-post.json.
Todo número do post sai de resultados/numeros-post.json.

Método (padronização indireta):
1. taxa de óbito de cada estrato (faixa etária x grupo de diagnóstico x urgência = 140 estratos), no conjunto inteiro;
2. óbitos esperados de cada hospital = soma, nas suas internações, da taxa do estrato;
3. razão O/E = óbitos observados / esperados (1,00 = o esperado para aquele perfil de pacientes);
4. intervalo de 95% da O/E pela aproximação de Byar (Poisson);
5. compara a classificação pela taxa bruta e pela O/E com o efeito verdadeiro do hospital.
A análise NÃO usa o efeito verdadeiro em nenhum passo de cálculo; ele só serve para conferir.

Uso: PYTHONDONTWRITEBYTECODE=1 python3 -I scripts/analisar.py
"""
import json, pathlib
import numpy as np
import pandas as pd

R = pathlib.Path(__file__).resolve().parent.parent
OUT = R / "resultados"; OUT.mkdir(exist_ok=True)

df = pd.read_csv(R / "dados" / "bruto" / "internacoes.csv.gz",
                 dtype={"hospital_id": "int16", "ano": "int16", "faixa_etaria": "int8",
                        "grupo_diag": "int8", "urgencia": "int8", "obito": "int8"})
verdade = pd.read_csv(R / "dados" / "hospitais_verdade.csv")

estrato = ["faixa_etaria", "grupo_diag", "urgencia"]
taxa_estrato = df.groupby(estrato)["obito"].mean().rename("p_estrato")
n_estratos = int(len(taxa_estrato))
df = df.join(taxa_estrato, on=estrato)

h = df.groupby("hospital_id").agg(internacoes=("obito", "size"), obitos=("obito", "sum"),
                                  esperados=("p_estrato", "sum")).reset_index()
h = h.merge(verdade[["hospital_id", "tipo", "efeito_verdadeiro"]], on="hospital_id")
h["taxa_bruta"] = h.obitos / h.internacoes
h["oe"] = h.obitos / h.esperados
# Byar: limites de Poisson para O, divididos por E
O = h.obitos.astype(float)
lo = O * (1 - 1 / (9 * O) - 1.96 / (3 * np.sqrt(O))) ** 3
O1 = O + 1
hi = O1 * (1 - 1 / (9 * O1) + 1.96 / (3 * np.sqrt(O1))) ** 3
h["oe_ic_inf"] = lo / h.esperados
h["oe_ic_sup"] = hi / h.esperados

assert abs(h.obitos.sum() - h.esperados.sum()) < 1e-6 * h.obitos.sum(), "soma de E deve igualar soma de O"
assert h.internacoes.sum() == len(df)

# conferência independente da O/E: recalcula E por merge em vez de join, para um hospital qualquer
amostra = int(h.hospital_id.iloc[len(h) // 2])
sub = df[df.hospital_id == amostra][estrato].merge(taxa_estrato.reset_index(), on=estrato, how="left")
assert abs(sub.p_estrato.sum() - float(h.loc[h.hospital_id == amostra, "esperados"].iloc[0])) < 1e-6

# classificações (1 = pior)
h["rank_bruta"] = h.taxa_bruta.rank(ascending=False, method="first").astype(int)
h["rank_oe"] = h.oe.rank(ascending=False, method="first").astype(int)
h["rank_verdade"] = h.efeito_verdadeiro.rank(ascending=False, method="first").astype(int)
h["sinal_acima"] = h.oe_ic_inf > 1          # O/E significativamente acima de 1
h["verdade_acima"] = h.efeito_verdadeiro > 0

top = 10
pior_bruta = set(h.nsmallest(top, "rank_bruta").hospital_id)
pior_oe = set(h.nsmallest(top, "rank_oe").hospital_id)
pior_verd = set(h.nsmallest(top, "rank_verdade").hospital_id)
top20_verd = set(h.nsmallest(20, "rank_verdade").hospital_id)
pior_metade = set(h[h.rank_verdade <= len(h) // 2].hospital_id)

spearman = lambda a, b: float(h[a].rank().corr(h[b].rank()))

g = h.groupby("tipo").agg(hospitais=("hospital_id", "size"), internacoes=("internacoes", "sum"),
                          obitos=("obitos", "sum"), esperados=("esperados", "sum"),
                          efeito_verdadeiro_medio=("efeito_verdadeiro", "mean")).reset_index()
g["taxa_bruta"] = g.obitos / g.internacoes
g["oe"] = g.obitos / g.esperados
g["pct_80_mais"] = [float((df.loc[df.hospital_id.isin(h[h.tipo == t].hospital_id), "faixa_etaria"] == 6).mean()) for t in g.tipo]
g["pct_urgencia"] = [float(df.loc[df.hospital_id.isin(h[h.tipo == t].hospital_id), "urgencia"].mean()) for t in g.tipo]
g.round(6).to_csv(OUT / "por_tipo.csv", index=False)
h.round(6).sort_values("rank_bruta").to_csv(OUT / "hospitais.csv", index=False)

ref = g.set_index("tipo").loc["referencia"]; ger = g.set_index("tipo").loc["geral"]
sinal = h[h.sinal_acima]
pequenos = h[h.internacoes < 2000]
N = {
    "_aviso": "DADOS FICTÍCIOS gerados por scripts/gerar_dados.py (semente 20261215)",
    "internacoes": int(len(df)),
    "hospitais": int(len(h)),
    "hospitais_referencia": int(ref.hospitais), "hospitais_gerais": int(ger.hospitais),
    "obitos": int(h.obitos.sum()),
    "taxa_geral": float(h.obitos.sum() / len(df)),
    "estratos": n_estratos,
    "anos": [int(df.ano.min()), int(df.ano.max())],
    "internacoes_min_hosp": int(h.internacoes.min()), "internacoes_max_hosp": int(h.internacoes.max()),
    "ref_taxa_bruta": float(ref.taxa_bruta), "geral_taxa_bruta": float(ger.taxa_bruta),
    "ref_oe": float(ref.oe), "geral_oe": float(ger.oe),
    "ref_pct_80_mais": float(ref.pct_80_mais), "geral_pct_80_mais": float(ger.pct_80_mais),
    "ref_pct_urgencia": float(ref.pct_urgencia), "geral_pct_urgencia": float(ger.pct_urgencia),
    "spearman_bruta_verdade": spearman("taxa_bruta", "efeito_verdadeiro"),
    "spearman_oe_verdade": spearman("oe", "efeito_verdadeiro"),
    "top10_bruta_acertos_top10_verdade": len(pior_bruta & pior_verd),
    "top10_oe_acertos_top10_verdade": len(pior_oe & pior_verd),
    "top10_bruta_no_top20_verdade": len(pior_bruta & top20_verd),
    "top10_oe_no_top20_verdade": len(pior_oe & top20_verd),
    "top10_bruta_na_pior_metade_verdade": len(pior_bruta & pior_metade),
    "top10_oe_na_pior_metade_verdade": len(pior_oe & pior_metade),
    "top10_bruta_referencia": int(h[h.hospital_id.isin(pior_bruta)].tipo.eq("referencia").sum()),
    "top10_oe_referencia": int(h[h.hospital_id.isin(pior_oe)].tipo.eq("referencia").sum()),
    "top10_bruta_lista": sorted(int(x) for x in pior_bruta),
    "top10_oe_lista": sorted(int(x) for x in pior_oe),
    "top10_verdade_lista": sorted(int(x) for x in pior_verd),
    "sinal_acima_hospitais": int(len(sinal)),
    "sinal_acima_verdade_acima": int(sinal.verdade_acima.sum()),
    "verdade_acima_total": int(h.verdade_acima.sum()),
    "pequenos_lt2000": int(len(pequenos)),
    "pequenos_no_top10_oe": int(h[h.hospital_id.isin(pior_oe)].internacoes.lt(2000).sum()),
    "pequenos_sinal_acima": int(pequenos.sinal_acima.sum()),
}
(OUT / "numeros-post.json").write_text(json.dumps(N, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(N, ensure_ascii=False, indent=2))
