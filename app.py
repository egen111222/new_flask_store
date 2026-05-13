from flask import Flask,render_template
from models import db
from models import (Item,Category,
                    Order,Creator,
                    AdminUser)
from dotenv import load_dotenv
import os
from flask_admin import Admin
from flask_admin.contrib.sqla import ModelView
from auth_lib import login_manager
from flask_session import Session
from auth_part import auth_app
from adapters import AdminView,ImageView
from flask_wtf.csrf import CSRFProtect
from items_part import items_app
from cart_part import cart_app
from mail_lib import mail
from mail_lib import send_message

load_dotenv()

app = Flask(__name__,
            static_url_path="")
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ["SQLALCHEMY_DATABASE_URI"]
app.secret_key = os.environ["SECRET_KEY"]
app.config["SESSION_TYPE"] = os.environ["SESSION_TYPE"]
app.config["MAIL_SERVER"]="smtp.gmail.com"
app.config["MAIL_PORT"]=587
app.config["MAIL_USE_TLS"]=True
app.config["MAIL_USERNAME"] = "egen11112222@gmail.com"
app.config["MAIL_PASSWORD"] = "tdagbmimbamwhuza"
#    tdag bmim bamw huza
db.init_app(app)



mail.init_app(app)


with app.app_context():
    db.create_all()

Session(app)

csrf = CSRFProtect(app)


login_manager.init_app(app)




app.register_blueprint(auth_app,
                       url_prefix="/auth")
app.register_blueprint(items_app)
app.register_blueprint(cart_app,
                       url_prefix="/cart")

@app.route("/important")
def important():
    return "Ну дуже важливо"


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html")

@app.errorhandler(500)
def server_error(error):
    return render_template("500.html")


admin = Admin(app, name='StoreSite')
admin.add_view(ImageView(Item, db.session))
admin.add_view(AdminView(Category, db.session))
admin.add_view(AdminView(Order, db.session))
admin.add_view(AdminView(Creator, db.session))
admin.add_view(AdminView(AdminUser, db.session))


if __name__ == "__main__":
    app.run()
