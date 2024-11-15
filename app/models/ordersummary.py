from flask import current_app as app

class Ordersummary:
    def __init__(self, order_id, user_id, total_cost, item_quantity, datetime_placed):
        self.order_id = order_id
        self.user_id = user_id
        self.total_cost = total_cost
        self.item_quantity = item_quantity
        self.datetime_placed = datetime_placed
        
    @staticmethod
    def ordersummary_get_userid(user_id):
        rows = app.db.execute('''
        SELECT order_id, user_id, total_cost, item_quantity, datetime_placed
        FROM OrderSummary
        WHERE user_id = :user_id
        ORDER BY datetime_placed DESC''',
        user_id = user_id)
        return [Ordersummary(*row) for row in rows] if rows else []

    @staticmethod
    def ordersummary_getall():
        rows = app.db.execute('''
        SELECT order_id, user_id, total_cost, item_quantity, datetime_placed
        FROM OrderSummary
        ORDER BY datetime_placed DESC''')
        return [Ordersummary(*row) for row in rows] if rows else []
 
