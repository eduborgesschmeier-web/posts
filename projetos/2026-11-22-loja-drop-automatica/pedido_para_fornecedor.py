"""Pedido aprovado -> mensagem pronta para o fornecedor.

Modo seguro: só gera o texto e grava em fila/. Não envia nada.
Uso: python pedido_para_fornecedor.py pedido_exemplo.json
"""
import csv
import json
import sys
from pathlib import Path

AQUI = Path(__file__).parent


def carregar_catalogo():
    with open(AQUI / "catalogo_piloto.csv", encoding="utf-8") as f:
        return {linha["sku"]: linha for linha in csv.DictReader(f)}


def montar_mensagem(pedido, catalogo):
    por_fornecedor = {}
    for item in pedido["itens"]:
        produto = catalogo[item["sku"]]
        por_fornecedor.setdefault(produto["fornecedor"], []).append((produto, item))
    mensagens = {}
    for fornecedor, itens in por_fornecedor.items():
        linhas = [f"Pedido {pedido['numero']}", "Itens:"]
        for produto, item in itens:
            linhas.append(f"- {item['qtd']}x {produto['produto']} ({produto['sku']}) tam/cor: {item.get('variacao', '-')}")
        c = pedido["cliente"]
        linhas += [
            "Enviar direto para o cliente:",
            f"{c['nome']} - {c['endereco']} - CEP {c['cep']} - tel {c['telefone']}",
            "Favor responder com o código de rastreio.",
        ]
        mensagens[fornecedor] = "\n".join(linhas)
    return mensagens


if __name__ == "__main__":
    pedido = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    fila = AQUI / "fila"
    fila.mkdir(exist_ok=True)
    for fornecedor, texto in montar_mensagem(pedido, carregar_catalogo()).items():
        destino = fila / f"{pedido['numero']}_{fornecedor}.txt"
        destino.write_text(texto, encoding="utf-8")
        print(f"[dry-run] {destino.name}\n{texto}\n")
