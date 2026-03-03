from app import app, db
from flask import render_template, url_for, redirect, session
from models import Game, Package, PackageStock, Order, OrderDetail
from datetime import datetime
import random, string


@app.route('/top-up/<int:game_id>')
def top_up_page(game_id):
    game = db.session.query(Game).filter_by(GameID=game_id).first()
    if not game:
        return "Game not found", 404

    cart_codes = session.get("cart", [])
    cart_games = []
    if cart_codes:
        cart_games = db.session.query(Game) \
            .filter(Game.GameCode.in_(cart_codes)) \
            .all()
    in_cart = game.GameCode in cart_codes

    packages = (
        db.session.query(Package)
        .join(PackageStock, Package.PackageID == PackageStock.PackageID)
        .filter(
            Package.GameID == game_id,
            Package.Status == True,
            PackageStock.AvailableQuantity > 0
        )
        .all()
    )

    return render_template(
        "pages/top-up.html",
        title=f"Top-up - {game.GameName}",
        game=game,
        cart_games=cart_games,
        in_cart=in_cart,
        packages=packages
    )


@app.route('/cart-action', methods=['POST'])
def cart_action():
    game_code = request.form.get("game_code")
    action = request.form.get("action")

    if "cart" not in session:
        session["cart"] = []

    if action == "add":
        if game_code not in session["cart"]:
            session["cart"].append(game_code)

    if action == "remove":
        if game_code in session["cart"]:
            session["cart"].remove(game_code)

    session.modified = True

    return redirect(request.referrer)


from flask import request, jsonify

@app.route("/api/check-player", methods=["POST"])
def check_player():
    user_id = request.form.get("user_id")
    server_id = request.form.get("server_id")

    if not user_id or not server_id:
        return jsonify({"success": False})

    if user_id == "123456789" and server_id == "1001":
        return jsonify({
            "success": True,
            "nickname": "Gamer001"
        })

    return jsonify({"success": False})

@app.route("/order", methods=["POST"])
def order():

    game_name = request.form.get("game_name")
    game_thumbnail = request.form.get("game_thumbnail")

    check_terms = request.form.get("check_terms")
    if not check_terms:
        return jsonify({"success": False, "error": "Terms not accepted"})

    user_name = request.form.get("user_name")
    if not user_name:
        return jsonify({"success": False, "error": "Missing user info"})

    check_payment = request.form.get("check_payment")
    if not check_payment:
        return jsonify({"success": False, "error": "Payment not selected"})

    package_code = request.form.get("check_package")
    if not package_code:
        return jsonify({"success": False, "error": "Package not selected"})

    package = db.session.query(Package).filter_by(PackageCode=package_code, Status=True).first()
    if not package:
        return jsonify({"success": False, "error": "Package not found or inactive"})

    stock = package.stock
    if not stock or stock.AvailableQuantity <= 0:
        return jsonify({"success": False, "error": "Package out of stock"})

    stock.AvailableQuantity -= 1
    stock.ReservedQuantity += 1

    order_code = "ORD" + ''.join(random.choices(string.digits, k=6))

    new_order = Order(
        OrderDate=datetime.utcnow(),
        OrderCode=order_code,
        Payment=check_payment,
        TotalAmount=package.Price
    )

    detail = OrderDetail(
        GameName=game_name,
        PackageCode=package.PackageCode,
        PackageName=package.PackageName,
        Quantity=1,
        Price=package.Price
    )
    new_order.details.append(detail)

    db.session.add(new_order)
    db.session.commit()

    session['last_order'] = {
        "order_code": order_code,
        "user_name": user_name,
        "payment": check_payment,
        "game_name": game_name,
        "game_thumbnail": game_thumbnail,
        "package_name": package.PackageName,
        "package_code": package.PackageCode,
        "price": package.Price
    }
    return redirect(url_for('invoice_page'))