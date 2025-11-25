from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
portifolio=Flask(__name__)
portifolio.config("SQLALCHEMY_DATABASE_URI")="sqlite:///database.db"
banco_de_dados=SQLAlchemy(portifolio)

class formulario(banco_de_dados.Model):
    id=banco_de_dados.Column(banco_de_dados.Integer, primary_key=True)
    nome=banco_de_dados.Column(banco_de_dados.String(50),nullable=False)
    email=banco_de_dados.Column(banco_de_dados.String(50),nullable=False)
    mensagem=banco_de_dados.Column(banco_de_dados.String(300),nullable=False)

@portifolio.route("/", methods=["GET","POST"])
def pgn_contato():
    if request.method=="POST":
        nome_cliente=request.form.get("nome")
        email_cliente=request.form.get("email")
        mensagem_cliente=request.form.get("message")   
        novo_contato=formulario(nome=nome_cliente, email=email_cliente, mensagem=mensagem_cliente)
        banco_de_dados.session.add(novo_contato)
        banco_de_dados.session.commit()

        return redirect(url_for("pgn_contato"))
    return render_template("index.html")
if __name__=="__main__":
    with portifolio.app_context():
        banco_de_dados.create_all()
        portifolio.run(debug=True)


