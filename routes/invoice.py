from app import app
from flask import session, redirect, url_for, render_template

@app.route('/invoice')
def invoice_page():
    order = session.get('last_order')

    if not order:
        return redirect(url_for('index'))

    session.pop('last_order', None)

    return render_template(
        "pages/invoice.html",
        title="Top-up",
        order=order
    )
