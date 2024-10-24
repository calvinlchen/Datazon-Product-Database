from flask import Blueprint, request, render_template
from .models.inventory import Inventory

bp = Blueprint('inventory_controller', __name__)

@bp.route('/seller', methods = ["GET"])
def inventory():
    seller_id = request.args.get('seller_id')
    inventories = []
    if seller_id:
        inventories = Inventory.inventory_get_sellerid(int(seller_id))

    return render_template('inventory.html', inventories = inventories)
