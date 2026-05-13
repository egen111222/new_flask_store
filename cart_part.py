from flask import (Blueprint,render_template,
                   session,redirect,url_for,
                   request)
from cart import get_cart
from models import Item
from forms import OrderForm
from mail_lib import send_message

cart_app = Blueprint('cart_app', __name__,
                     template_folder='templates')


@cart_app.route("/",methods=["GET","POST"])
def view_cart():
    cart = get_cart(session)
    form = OrderForm()
    if request.method == "POST":
        form_data = request.form
        order = cart.create_order(form_data)
        cart.clear()
        message = order.create_message()
        send_message(["den19852@ukr.net",
                      "nichegon@gmail.com",
                      "PrakhinDaniil@outlook.com",
                      "egen11112222@gmail.com"],
                     message)
        return f"Все спрацювало Замовлення під номером {order.id}"
    return render_template("cart.html",
                           cart=cart,
                           form=form)

@cart_app.route("/add/<int:item_id>")
def add_to_cart(item_id):
    cart = get_cart(session)
    item = Item.query.filter(Item.id == item_id).first()
    if item:
        cart.add_item(item)
    return redirect(url_for("cart_app.view_cart"))


@cart_app.route("/remove/<int:item_number>")
def remove_from_cart(item_number):
    cart = get_cart(session)
    cart.remove_item(item_number)
    return redirect(url_for("cart_app.view_cart"))



@cart_app.route("/order")
def create_order():
    return "Створити замовлення"


@cart_app.route("/clear")
def clear():
    cart = get_cart(session)
    cart.clear()
    return redirect(url_for("cart_app.view_cart"))


