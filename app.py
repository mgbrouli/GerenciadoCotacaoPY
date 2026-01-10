from flask import Flask, render_template, request, redirect, url_for
from model import db, Produto, Cotacao, Fornecedor
from services import processar_vencedores, gerar_arquivo_faltas, salvar_vencedores
import os 


app = Flask(__name__)

#Configurar banco de dados
#Cria arquivo de banco de dados na mesma pasta
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'banco.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

#Inicia banco com as config do app
db.init_app(app)

#Cria tabelas se elas não existirem
with app.app_context():
    db.create_all()


#Rota principal: Tela Cliente para cadastrar produtos
@app.route("/")
def index():
    produtos = Produto.query.all()
    return render_template('Cliente.html', produtos = produtos)

@app.route("/add_produto", methods=['POST'])
def add_prod():
    nome = request.form.get('nome')
    qtd = request.form.get('quantidade')
    if nome and qtd:
        novo_prod = Produto(nome = nome, quantidade = int(qtd))
        db.session.add(novo_prod)
        db.session.commit()
    return redirect(url_for('index'))

#Rota fornecedro onde ve a tabela e coloca os precos
@app.route("/fornecedor", methods=['GET', 'POST'])
def fornecedor():
    if request.method == 'POST':
        nome_empresa = request.form.get('empresa')

        #Primeiro, registramos o fornecedor
        vendedor = Fornecedor(nome_empresa = nome_empresa)
        db.session.add(vendedor)
        db.session.commit()


        #Aqui pegamos os preços enviados de cada produto
        produtos = Produto.query.all()
        for p in produtos:
            preco = request.form.get(f'preco_{p.id}')
            if preco and float(preco) > 0:
                nova_cotacao = Cotacao(
                    preco = float(preco),
                    produto_id = p.id,
                    fornecedor_id = vendedor.id
                )
                db.session.add(nova_cotacao)

        db.session.commit()
        return "Preços enviados com sucesso! Aguarde o resultado."
    
    produtos = Produto.query.all()
    return render_template('Fornecedor.html', produtos = produtos)


@app.route('/resultado')
def resultado():
    vencedores, faltas = processar_vencedores()
    gerar_arquivo_faltas(faltas)
    salvar_vencedores(vencedores)
    return render_template('Resultado.html', vencedores=vencedores, faltas=faltas)



if __name__ == "__main__":
    app.run(debug=True)