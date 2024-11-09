from flask import current_app as app


class Cart:
    def __init__(self, user_id, product_id, seller_id, product_name, seller_name, product_description, quantity, saved_for_later):
        self.user_id = user_id
        self.product_id = product_id
        self.seller_id = seller_id
        self.product_name = product_name
        self.seller_name = seller_name
        self.product_description = product_description
        self.quantity = quantity
        self.saved_for_later = saved_for_later

    @staticmethod
    def cart_get_userid(user_id):
        rows = app.db.execute('''
        SELECT C.user_id, C.product_id, C.seller_id, P.product_name, A.full_name AS seller_name, P.product_description, C.quantity, C.saved_for_later
        FROM CartItem C
        JOIN Product P ON C.product_id = P.product_id
        JOIN Account A ON C.seller_id = A.user_id
        WHERE C.user_id = :user_id''',
        user_id = user_id)
        return [Cart(*row) for row in rows] if rows else []

    @staticmethod
    def cart_getall():
        rows = app.db.execute('''
        SELECT C.user_id, C.product_id, C.seller_id, P.product_name, A.full_name AS seller_name, P.product_description, C.quantity, C.saved_for_later
        FROM CartItem C
        JOIN Product P ON C.product_id = P.product_id
        JOIN Account A ON C.seller_id = A.user_id''')
        return [Cart(*row) for row in rows] if rows else []


    