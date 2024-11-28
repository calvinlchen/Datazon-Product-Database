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
