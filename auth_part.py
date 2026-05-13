from flask import (Blueprint,render_template,
                   request,redirect,url_for)
from forms import AdminForm
from models import AdminUser
from flask_login import login_user,logout_user,login_required


auth_app = Blueprint('auth_app', __name__,
                     template_folder='templates')


@auth_app.route("/login",methods=["GET","POST"])
def login():
    form = AdminForm()
    if request.method == "POST":
        form_data = request.form
        admin = AdminUser.query\
                .filter(AdminUser.login == form_data.get("login"))\
                .filter(AdminUser.password == form_data.get("password"))\
                .first()
        if admin:
            login_user(admin)
            return redirect("/admin")
    return render_template("login.html",
                           form=form)


@auth_app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("auth_app.login"))





