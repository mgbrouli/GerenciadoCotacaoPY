from model import Produto, Cotacao, db
from datetime import datetime
import locale

def processar_vencedores():
    todos_produtos = Produto.query.all()
    vencedores = {}
    faltas = []


    for prod in todos_produtos:
        ofertas = Cotacao.query.filter_by(produto_id = prod.id).all()

        # Se não ha ofertas, adiciona a lista de faltas
        if not ofertas:
            faltas.append({
                'id': prod.id,
                'nome': prod.nome,
                'quantidade': prod.quantidade
            })
        else:
            #Encontra a cotação com menor preco usando python
            melhor_oferta = min(ofertas, key=lambda x:x.preco)

            vencedor_nome = melhor_oferta.fornecedor.nome_empresa

            item_vencedor = {
                'id': prod.id,
                'produto': prod.nome,
                'preco_vencedor': melhor_oferta.preco,
                'total_item': melhor_oferta.preco * prod.quantidade
            }

            if vencedor_nome not in vencedores:
                vencedores[vencedor_nome] = []

            vencedores[vencedor_nome].append(item_vencedor)

    return vencedores, faltas


def gerar_arquivo_faltas(faltas):
    with open("produtos_em_faltas.txt", "w", encoding="utf-8") as f:
        f.write("RELATORIO DE PRODUTOS NÃO COTADOS \n")
        f.write("="*35+"\n")
        for item in faltas:
            f.write(f"ID: {item['id']} | Produto: {item['nome']} | Qtd: {item['quantidade']}\n")

    return "Aqruivo gerado com sucesso!!"


def salvar_vencedores(vencedores):
    locale.setlocale(locale.LC_TIME, 'Portuguese_Brazil')
    now = datetime.now()
    date_string = now.strftime("%d%B%Y-%I%M %p")
    for names, prod in vencedores.items():  
        with open(f"cotacao_{names}-{date_string}.csv", "w", encoding="utf-8") as f:
            
            f.write(f"ID,Produto,Preco\n")
            for item in prod:
                f.write(f"{item['id']},{item['produto']},{item['preco_vencedor']}\n")
        