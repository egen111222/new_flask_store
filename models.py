from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from flask_login import UserMixin

db = SQLAlchemy()


order_items_table = db.Table('order_items_table',
    db.Column('order_id', db.Integer, db.ForeignKey('orders.id')),
    db.Column('item_id', db.Integer, db.ForeignKey('items.id'))
)

class Item(db.Model):
    __tablename__ = "items"
    id = db.Column(db.Integer,
                   primary_key=True)
    name = db.Column(db.String(150))
    description = db.Column(db.String(150))
    price = db.Column(db.Float)
    img = db.Column(db.String(150))
    category = db.relationship("Category",
                               back_populates="items")
    creator = db.relationship("Creator",
                              back_populates="items")

    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'))
    creator_id = db.Column(db.Integer, db.ForeignKey('creators.id'))

    def __str__(self):
        return self.name

    def create_message(self):
        return f""" {self.name}
{self.price}
{'-'*20}
"""
    
class Order(db.Model):
    __tablename__ = "orders"
    id = db.Column(db.Integer,
                   primary_key=True)
    name = db.Column(db.String(150),info={"label":"Повне Ім'я"})
    phone_or_email = db.Column(db.String(250),info={"label":"Телефон або емейл"})
    price = db.Column(db.Float)
    order_date = db.Column(db.DateTime,default=datetime.now)

    items = db.relationship('Item',
                            secondary=order_items_table,
                            back_populates="")
    def __str__(self):
        return f"{self.order_date} {self.name}"

    def create_message(self):
        message = f"""Замовлення Від {self.name}
Загальна вартість замовлення {self.price} грн

Зв'язатись можна через {self.phone_or_email}
Замовлення було оформлене {self.order_date}
{'-'*20}
"""
        for item in self.items:
            message += item.create_message()

        return message
        
        
    
class AdminUser(db.Model,
                UserMixin):
    __tablename__ = "admins"
    id = db.Column(db.Integer,
                   primary_key=True)
    login = db.Column(db.String(150),
                      info={"label":"Логін користувача"})
    password = db.Column(db.String(250))

    def __str__(self):
        return self.name


class Category(db.Model):
    __tablename__ = "categories"
    id = db.Column(db.Integer,
                   primary_key=True)
    name = db.Column(db.String(150))
    description = db.Column(db.String(250))
    items = db.relationship("Item")

    def __str__(self):
        return self.name
    
class Creator(db.Model):
    __tablename__ = "creators"
    id = db.Column(db.Integer,
                   primary_key=True)
    name = db.Column(db.String(150))
    description = db.Column(db.String(250))
    items = db.relationship("Item")
    
    def __str__(self):
        return self.name
    
