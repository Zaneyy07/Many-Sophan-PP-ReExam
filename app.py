from flask import Flask, render_template, request, redirect, url_for, make_response
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
import jwt
from functools import wraps
from datetime import datetime, timedelta
app = Flask(__name__)
app.secret_key = "super_secret_key_123"

# db config ---------------------------
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/db_top_up_v1'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
migrate = Migrate(app, db)
# db config ---------------------------

# models ------------------------------
from models import *
# models ------------------------------

# routes ------------------------------
ADMIN_EMAIL = "admin@gmail.com"
ADMIN_PASSWORD = "123"

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.cookies.get('access_token')
        if not token:
            return redirect(url_for('admin_login'))
        try:
            jwt.decode(token, app.secret_key, algorithms=["HS256"])
        except jwt.ExpiredSignatureError:
            return redirect(url_for('admin_login'))
        except jwt.InvalidTokenError:
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated

@app.route('/admin/login')
def admin_login():
    return render_template(
        "pages/login.html",
        title="Admin Login"
    )

@app.route('/admin/login/post', methods=['POST'])
def admin_login_post():
    email = request.form.get('email')
    password = request.form.get('password')

    if email == ADMIN_EMAIL and password == ADMIN_PASSWORD:

        token = jwt.encode(
            {
                "email": email,
                "exp": datetime.utcnow() + timedelta(minutes=30)
            },
            app.secret_key,
            algorithm="HS256"
        )

        resp = make_response(redirect(url_for('admin_sale_management')))
        resp.set_cookie(
            "access_token",
            token,
            httponly=True,
            samesite="Lax"
        )

        return resp

    return redirect(url_for('admin_login'))


@app.route('/admin/logout')
def admin_logout():
    resp = make_response(redirect(url_for('admin_login')))
    resp.delete_cookie('access_token')
    return resp

from routes import *
# routes ------------------------------
if __name__ == '__main__':
    app.run()
