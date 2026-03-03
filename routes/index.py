from app import app, db
from flask import render_template, session
from models import Game

from app import app
from flask import render_template
from models import Game, Region

@app.route('/')
def index():
    top_games = Game.query.join(Game.region) \
        .filter(Game.Top.in_([1, 2, 3]), Game.Status == True, Region.Status == True) \
        .order_by(Game.Top.asc()).all()

    normal_games = Game.query.join(Game.region) \
        .filter(~Game.Top.in_([1, 2, 3]), Game.Status == True, Region.Status == True) \
        .order_by(Game.Top.asc()).all()

    cart_codes = session.get("cart", [])

    cart_games = []
    if cart_codes:
        cart_games = db.session.query(Game) \
            .filter(Game.GameCode.in_(cart_codes)) \
            .all()

    return render_template("index.html", title="Top-up", top_games=top_games, normal_games=normal_games, cart_games=cart_games)
