from flask import Blueprint, request, render_template, redirect, url_for, jsonify, flash
from .models.account import Account

bp = Blueprint('account_controller', __name__)

@bp.route('/account', methods = ["GET"])
def account():
    user_id = request.args.get('user_id')
    account_details = None
    if user_id:
        account_details = Account.account_get_userid(int(user_id))
        account_details = account_details[0] if account_details else None
    return render_template('account.html', account = account_details)

@bp.route('/account/deposit', methods=["POST"])
def deposit():
    user_id = request.form.get('user_id')
    amount = request.form.get('amount')
    if not user_id or not amount:
        flash("Invalid user ID or amount.", "danger")
        return redirect(url_for('account_controller.account', user_id = user_id))
    success, message = Account.account_balance_deposit(int(user_id), float(amount))
    flash(message, "success" if success else "danger")
    return redirect(url_for('account_controller.account', user_id = user_id))

@bp.route('/account/withdrawal', methods=["POST"])
def withdrawal():
    user_id = request.form.get('user_id')
    amount = request.form.get('amount')
    if not user_id or not amount:
        flash("Invalid user ID or amount.", "danger")
        return redirect(url_for('account_controller.account', user_id = user_id))
    success, message = Account.account_balance_withdrawal(int(user_id), float(amount))
    flash(message, "success" if success else "danger")
    return redirect(url_for('account_controller.account', user_id = user_id))

@bp.route('/account/update_address', methods=["POST"])
def update_address():
    user_id = request.form.get('user_id')
    street = request.form.get('street')
    city = request.form.get('city')
    state = request.form.get('state')
    zip_code = request.form.get('zip_code')
    country = request.form.get('country')
    if not user_id:
        flash("User ID is required.", "danger")
        return redirect(url_for('account_controller.account', user_id = user_id))
    success, message = Account.update_address(user_id, street, city, state, zip_code, country)
    flash(message, "success" if success else "danger")
    referrer = request.referrer
    if "checkout" in referrer:
        return redirect(url_for('cart_controller.checkout', user_id = user_id))
    else:
        return redirect(url_for('account_controller.account', user_id = user_id))
