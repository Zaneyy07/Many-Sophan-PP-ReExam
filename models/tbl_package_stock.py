from app import db

class PackageStock(db.Model):
    __tablename__ = 'tbl_package_stock'
    StockID = db.Column(db.Integer, primary_key=True)
    PackageID = db.Column(db.Integer, db.ForeignKey('tbl_package.PackageID'), nullable=False)
    AvailableQuantity = db.Column(db.Integer, default=0)
    ReservedQuantity = db.Column(db.Integer, default=0)
    UpdatedAt = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())

    package = db.relationship('Package', back_populates='stock')