from flask import (Blueprint,render_template,
                   request,redirect,url_for)
from models import Item


items_app = Blueprint('items_app', __name__,
                      template_folder='templates')


@items_app.route("/")
def view_items():
    items = Item.query.all()
    return render_template("items.html",
                           items=items)

@items_app.route("/<int:item_id>")
def view_item(item_id):
    item = Item.query.filter(Item.id == item_id).first()
    return render_template("item.html",
                           item=item)
