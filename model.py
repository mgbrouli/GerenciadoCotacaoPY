from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class Produto(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    nome = db.Column(db.String(100), nullable = False)
    quantidade = db.Column(db.Integer, default=1)
    data_criacao = db.Column(db.DateTime, default= datetime.now)

class Fornecedor(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    nome_empresa = db.Column(db.String(100), nullable=False)

class Cotacao(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    preco = db.Column(db.Float, nullable=False)
    data_cotacao = db.Column(db.DateTime,default=datetime.now )

    #Chave extrangeiras (Relacionamentos)
    produto_id = db.Column(db.Integer, db.ForeignKey('produto.id'), nullable = False)
    fornecedor_id = db.Column(db.Integer, db.ForeignKey('fornecedor.id'), nullable = False)

    #Relacionamentos para facilitar a busca (ManyToOne)
    produto = db.relationship('Produto', backref='ofertas')
    fornecedor = db.relationship('Fornecedor', backref = 'minhas_cotacoes')
    