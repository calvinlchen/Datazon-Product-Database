from flask import Blueprint, request, render_template
from .models.product import Product

bp = Blueprint('product_controller', __name__)

@bp.route('/product', methods = ["GET"])
def product():
    top_k = request.args.get('top_k')
    products = []
    if top_k:
        products = Product.product_get_topk(int(top_k))

    return render_template('product.html', products = products)
