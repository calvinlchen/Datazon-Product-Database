from flask import Blueprint, request, render_template
from .models.ordersummary import Ordersummary
from .models.orderitem import Orderitem

bp = Blueprint('order_controller', __name__)

@bp.route('/order', methods = ["GET"])
def order():
    user_id = request.args.get('user_id')
    ordersummarys = []
    orderitems = []
    if user_id:
        ordersummarys = Ordersummary.ordersummary_get_userid(int(user_id))
        orderitems = Orderitem.orderitem_get_userid(int(user_id))

    return render_template('order.html', ordersummarys = ordersummarys, orderitems = orderitems)
