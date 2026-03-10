"""
Fare un sito che permette all'utente di creare una lista della spesa. 

Utente apre la pagina -> compila un piccolo form -> aggiungete al database il prodotto salvato e lo mostrate(o sulla stessa pagina o su un'altra)

1. Creare il database
    - creare una tabella per i prodotti. Avrà due campi: id, nome;
2. Creare la pagina per il form, che quindi servirà ad aggiungere un prodotto al database;
3. Creare la pagina che seleziona tutti i prodotti dalla tabella e li mostra a schermo.
"""

from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

db = SQLAlchemy()
app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///diary.db'
db.init_app(app)

class Product(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False, unique=True)

with app.app_context():
    db.create_all()

@app.route("/", methods=["GET", "POST"])
def product_create():
    if request.method == "POST":
        name = request.form["name"]
        product = Product(name=name)

        db.session.add(product)
        db.session.commit()
    
    return render_template("product.html")

@app.route("/product_list")
def lista_prodotti():
    products = db.session.execute(db.select(Product)).scalars()
    return render_template("products_list.html", products=products)

app.run(debug=True)