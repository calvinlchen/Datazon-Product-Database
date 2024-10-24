from flask import current_app as app

class Orderitem:
    def __init__(self, order_id, user_id, product_id, product_name, product_description, quantity, quantity_price, seller_id, seller_name, is_fulfilled):
        self.order_id = order_id
        self.user_id = user_id
        self.product_id = product_id
        self.product_name = product_name
        self.product_description = product_description
        self.quantity = quantity
        self.quantity_price = quantity_price
        self.seller_id = seller_id
        self.seller_name = seller_name
        self.is_fulfilled = is_fulfilled

    @staticmethod
    def orderitem_get_userid(user_id):
        rows = app.db.execute('''
        SELECT OS.order_id, OS.user_id, OI.product_id, P.product_name, P.product_description, OI.quantity, OI.quantity_price, OI.seller_id, A.full_name AS seller_name, OI.is_fulfilled
        FROM OrderSummary OS
        JOIN OrderItem OI ON OS.order_id = OI.order_id
        JOIN Product P ON OI.product_id = P.product_id
        JOIN Account A ON OI.seller_id = A.user_id
        WHERE OS.user_id = :user_id''',
        user_id = user_id)
        return [Orderitem(*row) for row in rows] if rows else []

    @staticmethod
    def orderitem_getall():
        rows = app.db.execute('''
        SELECT OS.order_id, OS.user_id, OI.product_id, P.product_name, P.product_description, OI.quantity, OI.quantity_price, OI.seller_id, A.full_name AS seller_name, OI.is_fulfilled
        FROM OrderSummary OS
        JOIN OrderItem OI ON OS.order_id = OI.order_id
        JOIN Product P ON OI.product_id = P.product_id
        JOIN Account A ON OI.seller_id = A.user_id''')
        return [Order(*row) for row in rows] if rows else []
