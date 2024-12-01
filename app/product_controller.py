from flask import Blueprint, request, render_template, redirect, url_for, jsonify, flash
from .models.product import Product
from .models.cart import Cart

bp = Blueprint('product_controller', __name__)

@bp.route('/product', methods = ["GET"])
# def product():
#     top_k = request.args.get('top_k')
#     products = []
#     if top_k:
#         products = Product.product_get_topk(int(top_k))

#     return render_template('product.html', products = products)


def product():
    # Get search and filter parameters from the request
    name_query = request.args.get('name_query', '')  # Search by product name
    sort_by = request.args.get('sort_by', '')  # Sort by '' if not provided
    
    # Fetch filtered products based on search and filter criteria
    products = Product.search_and_filter(name_query=name_query, sort_by=sort_by)
    
    # Group products by category_name
    categories = {}
    for product in products:
        if product.category_name not in categories:
            categories[product.category_name] = []
        categories[product.category_name].append(product)
    
    return render_template('product.html', categories=categories, name_query=name_query, sort_by=sort_by)

def index():
    name_query = request.args.get('name_query', '')
    sort_by = request.args.get('sort_by', '')
    category_id = request.args.get('category_id', None)

    # Query to get categories for the sidebar
    categories = db.session.query(Category).all()

    # Build the product query with filters
    query = db.session.query(Product, Category, ProductListing, Account).join(Category).join(ProductListing).join(Account)

    if name_query:
        query = query.filter(Product.product_name.ilike(f"%{name_query}%"))

    if category_id:
        query = query.filter(Product.category_id == category_id)

    if sort_by == 'cheapest':
        query = query.order_by(ProductListing.price.asc())
    elif sort_by == 'expensive':
        query = query.order_by(ProductListing.price.desc())
    
    
    products = query.all()

    return render_template('products.html', categories=categories, products=products)

@bp.route('/product/add_to_cart', methods=["POST"])
def add_to_cart():
    user_id = request.form.get('user_id')
    product_id = request.form.get('product_id')
    seller_id = request.form.get('seller_id')
    quantity = request.form.get('quantity')
    success, message = Cart.add_cart_item(int(user_id), int(product_id), int(seller_id), int(quantity))
    if success:
        flash(message, "success")
    else:
        flash(message, "danger")
    return redirect(url_for('product_controller.product'))
