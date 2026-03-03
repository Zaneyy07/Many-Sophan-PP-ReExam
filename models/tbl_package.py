from app import db

class Package(db.Model):
    __tablename__ = 'tbl_package'
    PackageID = db.Column(db.Integer, primary_key=True)
    GameID = db.Column(db.Integer, db.ForeignKey('tbl_game.GameID'), nullable=False)
    PackageName = db.Column(db.String(100), nullable=False)
    PackageImage = db.Column(db.String(200), nullable=False)
    Diamonds = db.Column(db.Integer, nullable=False)
    Price = db.Column(db.Float, nullable=False)
    Status = db.Column(db.Boolean, default=True)
    Noted = db.Column(db.String(100), nullable=True)
    PackageCode = db.Column(db.String(100), nullable=True)

    game = db.relationship('Game', back_populates='packages')
    stock = db.relationship('PackageStock', back_populates='package', uselist=False)