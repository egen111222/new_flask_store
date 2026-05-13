from wtforms_alchemy import ModelForm
from models import AdminUser,Order
from wtforms import PasswordField

class AdminForm(ModelForm):
    class Meta:
        model = AdminUser
    password = PasswordField('Password')


    
class OrderForm(ModelForm):
    class Meta:
        model = Order
        exclude = ["price"]


