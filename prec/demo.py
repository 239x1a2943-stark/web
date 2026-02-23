from flask import Flask,render_template
Azure = Flask(__name__)
@Azure.route("/")
def san():
    return render_template("index.html")
@Azure.route("/home")
def home():
    return render_template("home.html")
@Azure.route("/contact")
def contact():
    return render_template("contact.html")
@Azure.route("/about")
def about():
    return render_template("about.html")
@Azure.route("/product")
def product():
    return render_template("product.html")
Azure.run()

    
    