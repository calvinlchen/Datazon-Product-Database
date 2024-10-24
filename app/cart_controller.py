from flask import Blueprint, request, render_template
from .models.cart import Cart

bp = Blueprint('cart_controller', __name__)

@bp.route('/cart', methods = ["GET"])
def cart():
    user_id = request.args.get('user_id')
    carts = []
    if user_id:
        carts = Cart.cart_get_userid(int(user_id))

    return render_template('cart.html', carts = carts)
