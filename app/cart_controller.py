from flask import Blueprint, request, render_template, redirect, url_for, jsonify
from .models.cart import Cart

bp = Blueprint('cart_controller', __name__)

@bp.route('/cart', methods = ["GET"])
def cart():
    user_id = request.args.get('user_id')
    carts = []
    total_cost = 0
    if user_id:
        carts = Cart.cart_get_userid(int(user_id))
        total_cost = 0
        for cart in carts:
            if not cart.saved_for_later:
                total_cost += cart.price * cart.quantity
    return render_template('cart.html', carts = carts, total_cost = total_cost)


@bp.route('/cart/update_sfl', methods=["POST"])
def update_sfl():
    user_id = request.form.get('user_id')
    product_id = request.form.get('product_id')
    seller_id = request.form.get('seller_id')
    if user_id and product_id and seller_id:
        Cart.update_SFL_status(int(user_id), int(product_id), int(seller_id))
    return redirect(url_for('cart_controller.cart', user_id=user_id))
