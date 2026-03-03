from app import db

class Game(db.Model):
    __tablename__ = 'tbl_game'
    GameID = db.Column(db.Integer, primary_key=True)
    GameCode = db.Column(db.String(100), nullable=False, unique=True)
    GameName = db.Column(db.String(100), nullable=False)
    GameThumbnail = db.Column(db.String(200), nullable=False)
    Top = db.Column(db.Integer, nullable=False)
    CheckUser = db.Column(db.Integer, nullable=False)
    Status = db.Column(db.Boolean, default=True)

    RegionID = db.Column(db.Integer, db.ForeignKey('tbl_region.RegionID'), nullable=False)
    region = db.relationship('Region', back_populates='games')

    packages = db.relationship('Package', back_populates='game')