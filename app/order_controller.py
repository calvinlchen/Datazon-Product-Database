from flask import Blueprint, request, render_template, redirect, url_for, jsonify, flash
from .models.ordersummary import Ordersummary
from .models.orderitem import Orderitem

bp = Blueprint('order_controller', __name__)

@bp.route('/order', methods = ["GET"])
def order():
    user_id = request.args.get('user_id')
    ordersummarys = []
    orderitems = []
    fulfillment_status = {}
    if user_id:
        ordersummarys = Ordersummary.ordersummary_get_userid(int(user_id))
        orderitems = Orderitem.orderitem_get_userid(int(user_id))
        for summary in ordersummarys:
            order_id = summary.order_id
            items = [item for item in orderitems if item.order_id == order_id]
            if all(item.is_fulfilled for item in items):
                fulfillment_status[order_id] = "Fulfilled"
            else:
                fulfillment_status[order_id] = "Not Fulfilled"
    return render_template('order.html', ordersummarys = ordersummarys, orderitems = orderitems, fulfillment_status = fulfillment_status)
