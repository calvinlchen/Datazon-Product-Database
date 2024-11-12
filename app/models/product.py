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

  

    @staticmethod
    def search_and_filter(name_query=None, sort_by="recent", top_k=None):
        # Build the base query
        query = '''
        SELECT P.product_id, P.category_id, C.category_name, P.product_name, P.product_description, PL.seller_id, A.full_name AS seller_name, PL.price
        FROM Product P
        JOIN Category C ON P.category_id = C.category_id
        JOIN ProductListing PL ON P.product_id = PL.product_id
        JOIN Account A ON PL.seller_id = A.user_id
        '''

        if name_query:
            query += "WHERE LOWER(P.product_name) LIKE LOWER(:name_query) "

         # Add filtering for cheapest or most expensive
        if sort_by == "cheapest":
            query += "AND PL.price = (SELECT MIN(price) FROM ProductListing PL2 WHERE PL2.product_id = PL.product_id) "
        elif sort_by == "expensive":
            query += "AND PL.price = (SELECT MAX(price) FROM ProductListing PL2 WHERE PL2.product_id = PL.product_id) "

    # Optionally add sorting (e.g., by price or most recent)
    
        elif sort_by == "cheapest":
            query += "ORDER BY PL.price ASC "
        elif sort_by == "expensive":
            query += "ORDER BY PL.price DESC "
        elif not sort_by:  # This means 'sort_by' is either blank or None
            query += "ORDER BY P.product_name ASC"  # Or any default sorting you prefer
        # Limit results if top_k is specified
        if top_k:
            query += "LIMIT :top_k"

        # Execute query with parameters
        rows = app.db.execute(query, name_query=f"%{name_query}%", top_k=top_k)

        return [Product(*row) for row in rows] if rows else []

     
