from flask import current_app as app

class Product:
    def __init__(self, product_id, category_id, category_name, product_name, product_description, seller_id, seller_name, price):
        self.product_id = product_id
        self.category_id = category_id
        self.category_name = category_name
        self.product_name = product_name
        self.product_description = product_description
        self.seller_id = seller_id
        self.seller_name = seller_name
        self.price = price

    @staticmethod
    def product_get_topk(top_k):
        rows = app.db.execute('''
        SELECT P.product_id, P.category_id, C.category_name, P.product_name, P.product_description, PL.seller_id, A.full_name AS seller_name, PL.price
        FROM Product P
        JOIN Category C ON P.category_id = C.category_id
        JOIN ProductListing PL ON P.product_id = PL.product_id
        JOIN Account A ON PL.seller_id = A.user_id
        ORDER BY PL.price DESC
        LIMIT :top_k''',
        top_k = top_k)
        return [Product(*row) for row in rows] if rows else []

    @staticmethod
    def product_getall():
        rows = app.db.execute('''
        SELECT P.product_id, P.category_id, C.category_name, P.product_name, P.product_description, PL.seller_id, A.full_name AS seller_name, PL.price
        FROM Product P
        JOIN Category C ON P.category_id = C.category_id
        JOIN ProductListing PL ON P.product_id = PL.product_id
        JOIN Account A ON PL.seller_id = A.user_id''')
        return [Product(*row) for row in rows] if rows else []
