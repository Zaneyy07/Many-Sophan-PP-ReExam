from app import db
from datetime import datetime

class Order(db.Model):
    __tablename__ = 'tbl_order'
    OrderID = db.Column(db.Integer, primary_key=True)
    OrderDate = db.Column(db.DateTime, default=datetime.utcnow)
    OrderCode = db.Column(db.String(20), unique=True)
    Payment = db.Column(db.String(20), nullable=False)
    TotalAmount = db.Column(db.Float, nullable=False)

    details = db.relationship('OrderDetail', back_populates='order', cascade='all, delete-orphan')

class OrderDetail(db.Model):
    __tablename__ = 'tbl_orderdetail'
    OrderDetailID = db.Column(db.Integer, primary_key=True)
    OrderID = db.Column(db.Integer, db.ForeignKey('tbl_order.OrderID'), nullable=False)
    GameName = db.Column(db.String(100), nullable=False)
    PackageCode = db.Column(db.String(100), nullable=False)
    PackageName = db.Column(db.String(100), nullable=False)
    Quantity = db.Column(db.Integer, nullable=False)
    Price = db.Column(db.Float, nullable=False)

    order = db.relationship('Order', back_populates='details')

