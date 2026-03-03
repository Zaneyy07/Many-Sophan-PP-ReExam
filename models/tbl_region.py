from app import db

class Region(db.Model):
    __tablename__ = 'tbl_region'
    RegionID = db.Column(db.Integer, primary_key=True)
    RegionName = db.Column(db.String(100), nullable=False)
    RegionFlag = db.Column(db.String(200), nullable=False)
    CurrencyCode = db.Column(db.String(10), nullable=False)
    CurrencySymbol = db.Column(db.String(5), nullable=False)
    Status = db.Column(db.Boolean, default=True)

    games = db.relationship('Game', back_populates='region')