from flask import Blueprint, request, render_template, redirect, url_for, jsonify, flash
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
        flash("Item successfully moved!", "success")
    return redirect(url_for('cart_controller.cart', user_id = user_id))

@bp.route('/cart/delete_item', methods=["POST"])
def delete_item():
    user_id = request.form.get('user_id')
    product_id = request.form.get('product_id')
    seller_id = request.form.get('seller_id')
    if user_id and product_id and seller_id:
        Cart.delete_cart_item(int(user_id), int(product_id), int(seller_id))
        flash("Item successfully deleted!", "success")
    return redirect(url_for('cart_controller.cart', user_id = user_id))

@bp.route('/cart/update_quantity', methods=["POST"])
def update_quantity():
    user_id = request.form.get('user_id')
    product_id = request.form.get('product_id')
    seller_id = request.form.get('seller_id')
    updated_quantity = request.form.get('quantity')
    if user_id and product_id and seller_id and updated_quantity:
        success, message = Cart.update_item_quantity(int(user_id), int(product_id), int(seller_id), int(updated_quantity))
        if not success:
            flash(message, 'danger')
        else:
            flash(message, 'success')
    return redirect(url_for('cart_controller.cart', user_id=user_id))

@bp.route('/cart/checkout', methods = ["GET"])
def checkout():
    user_id = request.args.get('user_id')
    checkout_items = []
    total_cost = 0
    if user_id:
        checkout_items = Cart.cart_checkout(int(user_id))
        total_cost = 0
        for items in checkout_items:
            total_cost += items.price * items.quantity
    return render_template('checkout.html', checkout_items = checkout_items, total_cost = total_cost, user_id = user_id)
