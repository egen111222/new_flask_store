from flask_login import LoginManager
from models import AdminUser

login_manager = LoginManager()

@login_manager.user_loader
def load_user(admin_id):
    return AdminUser.query.get(admin_id)
