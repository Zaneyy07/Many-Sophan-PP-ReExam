from app import app, db, token_required
from flask import  render_template, request, redirect, url_for
from models import Game, Region, Package, PackageStock, Order, OrderDetail
from werkzeug.utils import secure_filename
import os, uuid
from sqlalchemy import func

@app.route('/admin/sale-management')
@token_required
def admin_sale_management():

    orders = Order.query.order_by(Order.OrderDate.desc()).all()

    return render_template(
        "pages/managements/sale-mgt.html",
        title="Top-up",
        orders=orders
    )

@app.route('/admin/sale-management/delete/<int:order_id>', methods=['POST'])
@token_required
def admin_delete_order(order_id):
    order = Order.query.get_or_404(order_id)
    db.session.delete(order)
    db.session.commit()
    return redirect(url_for('admin_sale_management'))

@app.route('/admin/sale-management/edit/<int:order_id>')
@token_required
def admin_edit_order(order_id):
    order = Order.query.get_or_404(order_id)
    return render_template(
        "pages/managements/edit/sale-edit.html",
        order=order
    )

@app.route('/admin/sale-management/update/<int:order_id>', methods=['POST'])
@token_required
def admin_update_order(order_id):
    order = Order.query.get_or_404(order_id)

    order.OrderCode = request.form.get("OrderCode")
    order.Payment = request.form.get("Payment")
    order.TotalAmount = float(request.form.get("TotalAmount"))

    order.details.clear()

    GameNames = request.form.getlist("GameName[]")
    PackageNames = request.form.getlist("PackageName[]")
    PackageCodes = request.form.getlist("PackageCode[]")
    Quantities = request.form.getlist("Quantity[]")
    Prices = request.form.getlist("Price[]")

    for i in range(len(GameNames)):
        detail = OrderDetail(
            GameName=GameNames[i],
            PackageName=PackageNames[i],
            PackageCode=PackageCodes[i],
            Quantity=int(Quantities[i]),
            Price=float(Prices[i])
        )
        order.details.append(detail)

    db.session.commit()
    return redirect(url_for('admin_sale_management'))

@app.route('/admin/game-management')
@token_required
def admin_game_management():
    games = db.session.query(Game).order_by(Game.GameID.desc()).all()
    return render_template(
        "pages/managements/game-mgt.html",
        title="Top-up", games = games
    )

@app.route('/admin/game-management/add')
@token_required
def admin_game_add():
    regions = db.session.query(Region).all()
    return render_template(
        "pages/managements/add/game-add.html",
        title="Top-up", regions = regions
    )

@app.route('/admin/game-management/edit/<int:game_id>')
@token_required
def admin_game_edit(game_id):
    game = db.session.query(Game).filter_by(GameID=game_id).first_or_404()
    regions = db.session.query(Region).all()

    if request.method == "POST":
        pass

    return render_template(
        "pages/managements/edit/game-edit.html",
        title="Edit Game",
        game=game,
        regions=regions
    )

@app.route('/admin/game-management/post-game', methods=['POST'])
@token_required
def admin_post_game():

    GameName = request.form.get("GameName")
    GameCode = request.form.get("GameCode")
    RegionID = request.form.get("RegionID")
    Top = request.form.get("Top")
    Status = request.form.get("Status")
    CheckUser = request.form.get("CheckUser")

    file = request.files.get("GameThumbnail")
    filename = None

    if file and file.filename:
        filename = secure_filename(file.filename)
        save_path = os.path.join("static/images/games", filename)
        file.save(save_path)

    new_game = Game(
        GameName=GameName,
        GameCode=GameCode,
        GameThumbnail=filename,
        Top=int(Top),
        Status=bool(int(Status)),
        CheckUser=int(CheckUser),
        RegionID=int(RegionID)
    )

    db.session.add(new_game)
    db.session.commit()

    return redirect(url_for('admin_game_management'))

@app.route('/admin/game-management/update/<int:game_id>', methods=['POST'])
@token_required
def admin_update_game(game_id):

    game = Game.query.filter_by(GameID=game_id).first_or_404()

    game.GameName = request.form.get("GameName")
    game.GameCode = request.form.get("GameCode")
    game.RegionID = int(request.form.get("RegionID"))
    game.Top = int(request.form.get("Top"))
    game.Status = bool(int(request.form.get("Status")))
    game.CheckUser = int(request.form.get("CheckUser"))

    file = request.files.get("GameThumbnail")

    if file and file.filename:
        if game.GameThumbnail:
            old_path = os.path.join("static/images/games", game.GameThumbnail)
            if os.path.exists(old_path):
                os.remove(old_path)

        ext = file.filename.split('.')[-1]
        new_filename = f"{uuid.uuid4().hex}.{ext}"
        file.save(os.path.join("static/images/games", new_filename))

        game.GameThumbnail = new_filename

    db.session.commit()

    return redirect(url_for('admin_game_management'))

@app.route('/admin/game-management/delete/<int:game_id>', methods=['POST'])
@token_required
def admin_game_delete(game_id):
    game = db.session.query(Game).filter_by(GameID=game_id).first_or_404()

    if game.GameThumbnail:
        path = os.path.join("static/images/games", game.GameThumbnail)
        if os.path.exists(path):
            os.remove(path)

    db.session.delete(game)
    db.session.commit()

    return redirect(url_for('admin_game_management'))

@app.route('/admin/region-management')
@token_required
def admin_region_management():
    regions = db.session.query(Region).order_by(Region.RegionID.desc()).all()
    return render_template(
        "pages/managements/region-mgt.html",
        title="Top-up",  regions= regions
    )

@app.route('/admin/region-management/add')
@token_required
def admin_region_add():
    return render_template(
        "pages/managements/add/region-add.html",
        title="Top-up"
    )

@app.route('/admin/region-management/post-region', methods=['POST'])
@token_required
def admin_post_region():

    RegionName = request.form.get("RegionName")
    CurrencyCode = request.form.get("CurrencyCode")
    CurrencySymbol = request.form.get("CurrencySymbol")
    Status = bool(int(request.form.get("Status")))

    file = request.files.get("RegionFlag")

    if not file or not file.filename:
        return redirect(url_for('admin_region_management'))

    ext = file.filename.split('.')[-1]
    filename = f"{uuid.uuid4().hex}.{ext}"

    save_path = os.path.join("static/images/flags", filename)
    file.save(save_path)

    new_region = Region(
        RegionName=RegionName,
        RegionFlag=filename,
        CurrencyCode=CurrencyCode,
        CurrencySymbol=CurrencySymbol,
        Status=Status
    )

    db.session.add(new_region)
    db.session.commit()

    return redirect(url_for('admin_region_management'))

@app.route('/admin/region-management/delete/<int:region_id>', methods=['POST'])
@token_required
def admin_region_delete(region_id):

    region = Region.query.filter_by(RegionID=region_id).first_or_404()

    if region.games:
        return redirect(url_for('admin_region_management'))

    if region.RegionFlag:
        import os
        path = os.path.join("static/images/regions", region.RegionFlag)
        if os.path.exists(path):
            os.remove(path)

    db.session.delete(region)
    db.session.commit()

    return redirect(url_for('admin_region_management'))

@app.route('/admin/package-management')
@token_required
def admin_package_management():

    games = db.session.query(
        Game.GameID,
        Game.GameName,
        Game.GameThumbnail,
        func.count(Package.PackageID).label("total_packages")
    ).outerjoin(Package, Game.GameID == Package.GameID) \
     .group_by(Game.GameID) \
     .all()

    return render_template(
        "pages/managements/package-mgt.html",
        title="Package Management",
        games=games
    )

@app.route('/admin/package-management/game-package/<int:game_id>')
@token_required
def admin_game_package_management(game_id):

    game = Game.query.get_or_404(game_id)

    packages = db.session.query(Package).filter_by(GameID=game_id).all()

    return render_template(
        "pages/managements/game-package-mgt.html",
        title="Game Packages",
        game=game,
        packages=packages
    )

@app.route('/admin/package-management/add/<int:game_id>')
@token_required
def admin_add_package(game_id):
    game = Game.query.get_or_404(game_id)
    return render_template("pages/managements/add/package-add.html", game=game)

@app.route('/admin/package-management/edit/<int:package_id>')
@token_required
def admin_edit_package(package_id):

    package = Package.query.get_or_404(package_id)
    game = package.game

    return render_template(
        "pages/managements/edit/package-edit.html",
        package=package,
        game=game
    )

@app.route('/admin/package-management/update/<int:package_id>', methods=['POST'])
@token_required
def admin_update_package(package_id):

    package = Package.query.get_or_404(package_id)

    package.PackageName = request.form.get("PackageName")
    package.PackageCode = request.form.get("PackageCode")
    package.Diamonds = int(request.form.get("Diamonds"))
    package.Price = float(request.form.get("Price"))
    package.Status = bool(int(request.form.get("Status")))
    package.Noted = request.form.get("Noted")

    StockQty = int(request.form.get("Stock"))

    if package.stock:
        package.stock.AvailableQuantity = StockQty

    file = request.files.get("PackageImage")
    if file and file.filename:

        if package.PackageImage:
            old_path = os.path.join("static/images/packages", package.PackageImage)
            if os.path.exists(old_path):
                os.remove(old_path)

        ext = file.filename.split('.')[-1]
        filename = f"{uuid.uuid4().hex}.{ext}"
        file.save(os.path.join("static/images/packages", filename))

        package.PackageImage = filename

    db.session.commit()

    return redirect(
        url_for('admin_game_package_management', game_id=package.GameID)
    )

@app.route('/admin/package-management/delete/<int:package_id>', methods=['POST'])
@token_required
def admin_delete_package(package_id):

    package = Package.query.get_or_404(package_id)

    if package.PackageImage:
        import os
        path = os.path.join("static/images/packages", package.PackageImage)
        if os.path.exists(path):
            os.remove(path)

    db.session.delete(package)
    db.session.commit()

    return redirect(request.referrer)

@app.route('/admin/package-management/post/<int:game_id>', methods=['POST'])
def admin_post_package(game_id):

    PackageName = request.form.get("PackageName")
    PackageCode = request.form.get("PackageCode")
    Diamonds = int(request.form.get("Diamonds"))
    Price = float(request.form.get("Price"))
    StockQty = int(request.form.get("Stock"))
    Status = bool(int(request.form.get("Status")))
    Noted = request.form.get("Noted")

    file = request.files.get("PackageImage")
    ext = file.filename.split('.')[-1]
    filename = f"{uuid.uuid4().hex}.{ext}"
    file.save(os.path.join("static/images/packages", filename))

    new_package = Package(
        GameID=game_id,
        PackageName=PackageName,
        PackageCode=PackageCode,
        Diamonds=Diamonds,
        Price=Price,
        Status=Status,
        Noted=Noted,
        PackageImage=filename
    )

    db.session.add(new_package)
    db.session.flush()

    stock = PackageStock(
        PackageID=new_package.PackageID,
        AvailableQuantity=StockQty,
        ReservedQuantity=0
    )

    db.session.add(stock)
    db.session.commit()

    return redirect(url_for('admin_game_package_management', game_id=game_id))