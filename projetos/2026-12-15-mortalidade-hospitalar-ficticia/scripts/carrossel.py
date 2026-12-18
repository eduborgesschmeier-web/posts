"""Carrossel de 6 páginas 1080x1350 no molde de posts/imagens/gerar.py (só o CSS; sem logotipo).
Todos os números vêm de resultados/numeros-post.json. DADOS FICTÍCIOS: o rodapé de toda página diz isso.
Uso: PYTHONDONTWRITEBYTECODE=1 python3 -I scripts/carrossel.py && node scripts/render.js
"""
import json, pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent
FONTES = (R / "fontes").resolve().as_uri()
molde = (R.parent.parent / "imagens" / "gerar.py").read_text(encoding="utf-8")
CSS = eval('f"""' + re.search(r'CSS = f"""(.*?)"""', molde, re.S).group(1) + '"""')
CSS += ".rodape span{white-space:nowrap} .rodape span:nth-child(2){color:#F4B24A}"
N = json.load(open(R / "resultados" / "numeros-post.json", encoding="utf-8"))

br = lambda v, d=2: f"{v:.{d}f}".replace(".", ",")
pc = lambda v, d=1: br(v * 100, d) + "%"
milhar = lambda v: f"{v:,}".replace(",", ".")
RODAPE = "Dados fictícios · semente 20261215 · 15/12/2026"
T = 6

def slide(rot, corpo, i):
    return (f'<section class="slide"><div class="rot">{rot}</div><div class="corpo">{corpo}</div>'
            f'<div class="rodape"><span>Bruta x O/E</span><span>{RODAPE}</span><span>{i}/{T}</span></div></section>')

def barras_acertos():
    d = [("Taxa bruta", N["top10_bruta_acertos_top10_verdade"], "#5A646B"),
         ("Razão O/E (ajustada)", N["top10_oe_acertos_top10_verdade"], "#35C6F4")]
    W = 904; esc = 760 / 10
    s = [f'<svg viewBox="0 0 {W} 360" width="{W}" height="360">']
    for k, (nome, v, cor) in enumerate(d):
        y = 20 + k * 160
        s.append(f'<text x="0" y="{y+26}" font-size="30" font-weight="700" fill="#F4F7F8">{nome}</text>')
        s.append(f'<rect x="0" y="{y+44}" width="{760}" height="64" rx="4" fill="rgba(244,247,248,.08)"/>')
        s.append(f'<rect x="0" y="{y+44}" width="{v*esc:.1f}" height="64" rx="4" fill="{cor}"/>')
        s.append(f'<text x="{v*esc+16:.1f}" y="{y+90}" font-size="38" font-weight="700" fill="#F4F7F8">{v} de 10</text>')
    s.append('<line x1="0" y1="10" x2="0" y2="340" stroke="rgba(244,247,248,.3)"/></svg>')
    return "".join(s)

p = [
 slide("Projeto de dados · <b>dados fictícios</b>",
  f'<h1>O hospital com mais óbitos é o <em>pior</em> hospital?</h1>'
  f'<p class="lide">Simulei {milhar(N["internacoes"])} internações em {N["hospitais"]} hospitais e plantei a resposta certa. '
  f'Dos 10 piores pela taxa bruta, só {N["top10_bruta_acertos_top10_verdade"]} estava entre os 10 piores de verdade.</p>', 1),
 slide("O paradoxo",
  f'''<h2>Quem recebe os casos graves parece pior.</h2>
  <table><tr><th>Medida</th><th>Referência ({N["hospitais_referencia"]})</th><th>Gerais ({N["hospitais_gerais"]})</th></tr>
  <tr><td>Taxa bruta de óbito</td><td class="n">{pc(N["ref_taxa_bruta"],2)}</td><td>{pc(N["geral_taxa_bruta"],2)}</td></tr>
  <tr><td>Pacientes com 80 anos ou mais</td><td>{pc(N["ref_pct_80_mais"])}</td><td>{pc(N["geral_pct_80_mais"])}</td></tr>
  <tr><td>Internações de urgência</td><td>{pc(N["ref_pct_urgencia"])}</td><td>{pc(N["geral_pct_urgencia"])}</td></tr>
  <tr><td>Óbitos observados ÷ esperados (O/E)</td><td class="s">{br(N["ref_oe"])}</td><td>{br(N["geral_oe"])}</td></tr></table>
  <div class="aviso" style="font-size:27px">Taxa bruta {br(N["ref_taxa_bruta"]/N["geral_taxa_bruta"],1)} vezes maior, e O/E abaixo de 1: morre menos do que o perfil dos pacientes prevê.</div>''', 2),
 slide("Quem acha os 10 piores",
  f'<h2>Acertos entre os 10 piores <em>de verdade</em>.</h2><div style="margin-top:48px">{barras_acertos()}</div>'
  f'<p class="lide" style="font-size:30px;margin-top:20px">Os 10 piores pela taxa bruta: {N["top10_bruta_referencia"]} são hospitais de referência. '
  f'Pela O/E: {N["top10_oe_referencia"]}.</p>', 3),
 slide("Conferindo com a verdade plantada",
  f'''<h2>A ajustada segue a verdade. A bruta, nem tanto.</h2><div class="grade">
  <div class="num"><strong>{br(N["spearman_bruta_verdade"])}</strong><span>correlação de postos entre taxa bruta e efeito verdadeiro</span></div>
  <div class="num"><strong style="color:#35C6F4">{br(N["spearman_oe_verdade"])}</strong><span>correlação de postos entre O/E e efeito verdadeiro</span></div></div>
  <div class="aviso" style="font-size:28px">{N["sinal_acima_hospitais"]} hospitais ficaram com O/E acima de 1 com 95% de confiança. Todos os {N["sinal_acima_verdade_acima"]} tinham, de fato, efeito verdadeiro pior que o neutro.</div>''', 4),
 slide("Como foi feito",
  f'''<h2>Padronização indireta, em 3 passos.</h2><div style="margin-top:44px">
  <div class="passo"><div class="i">1</div><div><h3>Taxa de cada perfil</h3><p>{N["estratos"]} estratos: faixa etária x grupo de diagnóstico x urgência.</p></div></div>
  <div class="passo"><div class="i">2</div><div><h3>Óbitos esperados por hospital</h3><p>Soma da taxa do estrato de cada internação: o que se esperaria com aqueles pacientes.</p></div></div>
  <div class="passo"><div class="i">3</div><div><h3>O/E com intervalo de 95%</h3><p>Observado ÷ esperado. Hospital pequeno ganha intervalo largo, e não vira manchete por acaso.</p></div></div></div>''', 5),
 slide("O limite",
  '<h2>O ajuste só corrige o que foi <em>medido</em>.</h2>'
  '<p class="lide">Aqui a O/E acertou porque a simulação só usa idade, diagnóstico e urgência, e o ajuste mediu os três. '
  'No dado real há gravidade que não vai para o registro, código de diagnóstico mal preenchido e paciente transferido.</p>'
  '<div class="aviso">Antes de ranquear, pergunte: comparando o quê com o quê?</div>', 6),
]
(R / "linkedin" / "html").mkdir(parents=True, exist_ok=True)
(R / "linkedin" / "html" / "carrossel.html").write_text(
    f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body>{"".join(p)}</body>', encoding="utf-8")
print("ok: linkedin/html/carrossel.html")
