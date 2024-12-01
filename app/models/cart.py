from flask import current_app as app

class Cart:
    def __init__(self, user_id, product_id, seller_id, product_name, seller_name, product_description, quantity, price, saved_for_later):
        self.user_id = user_id
        self.product_id = product_id
        self.seller_id = seller_id
        self.product_name = product_name
        self.seller_name = seller_name
        self.product_description = product_description
        self.quantity = quantity
        self.price = price
        self.saved_for_later = saved_for_later

    @staticmethod
    def cart_get_userid(user_id):
        rows = app.db.execute('''
        SELECT C.user_id, C.product_id, C.seller_id, P.product_name, A.full_name AS seller_name, P.product_description, C.quantity, PL.price, C.saved_for_later
        FROM CartItem C
        JOIN Product P ON C.product_id = P.product_id
        JOIN Account A ON C.seller_id = A.user_id
        JOIN ProductListing PL ON C.product_id = PL.product_id AND C.seller_id = PL.seller_id
        WHERE C.user_id = :user_id''',
        user_id = user_id)
        return [Cart(*row) for row in rows] if rows else []

    @staticmethod
    def cart_getall():
        rows = app.db.execute('''
        SELECT C.user_id, C.product_id, C.seller_id, P.product_name, A.full_name AS seller_name, P.product_description, C.quantity, PL.price, C.saved_for_later
        FROM CartItem C
        JOIN Product P ON C.product_id = P.product_id
        JOIN Account A ON C.seller_id = A.user_id
        JOIN ProductListing PL ON C.product_id = PL.product_id AND C.seller_id = PL.seller_id''')
        return [Cart(*row) for row in rows] if rows else []

    @staticmethod
    def update_SFL_status(user_id, product_id, seller_id):
        app.db.execute('''
        UPDATE CartItem
        SET saved_for_later = NOT saved_for_later
        WHERE user_id = :user_id AND product_id = :product_id AND seller_id = :seller_id''',
        user_id = user_id,
        product_id = product_id,
        seller_id = seller_id)
        return

    @staticmethod
    def delete_cart_item(user_id, product_id, seller_id):
        app.db.execute('''
        DELETE FROM CartItem
        WHERE user_id = :user_id AND product_id = :product_id AND seller_id = :seller_id''',
        user_id = user_id,
        product_id = product_id,
        seller_id = seller_id)
        return

    @staticmethod
    def update_item_quantity(user_id, product_id, seller_id, updated_quantity):
        rows = app.db.execute('''
        SELECT PL.inventory_count
        FROM ProductListing PL
        WHERE PL.product_id = :product_id AND PL.seller_id = :seller_id''',
        product_id=product_id,
        seller_id=seller_id)
        if not rows:
            return False, "Invalid product or seller."
        inventory_count = rows[0][0]
        if updated_quantity <= 0:
            return False, "Quantity must be greater than 0."
        elif updated_quantity > inventory_count:
            return False, f"Quantity exceeds inventory limit of {inventory_count}."
        app.db.execute('''
        UPDATE CartItem
        SET quantity = :updated_quantity
        WHERE user_id = :user_id AND product_id = :product_id AND seller_id = :seller_id''',
        user_id=user_id,
        product_id=product_id,
        seller_id=seller_id,
        updated_quantity=updated_quantity) 
        return True, "Quantity updated successfully."

    @staticmethod
    def cart_checkout(user_id):
        rows = app.db.execute('''
        SELECT C.user_id, C.product_id, C.seller_id, P.product_name, A.full_name AS seller_name, P.product_description, C.quantity, PL.price, C.saved_for_later
        FROM CartItem C
        JOIN Product P ON C.product_id = P.product_id
        JOIN Account A ON C.seller_id = A.user_id
        JOIN ProductListing PL ON C.product_id = PL.product_id AND C.seller_id = PL.seller_id
        WHERE C.user_id = :user_id AND saved_for_later = False''',
        user_id = user_id)
        return [Cart(*row) for row in rows] if rows else []

    @staticmethod
    def add_cart_item(user_id, product_id, seller_id, quantity):
        user_exists = app.db.execute('''
        SELECT *
        FROM Account
        WHERE user_id = :user_id''', 
        user_id = user_id)
        if not user_exists:
            return False, "User ID does not exist."
        if quantity <= 0:
            return False, "Quantity must be greater than 0."
        rows = app.db.execute('''
        SELECT PL.inventory_count
        FROM ProductListing PL
        WHERE PL.product_id = :product_id AND PL.seller_id = :seller_id''',
        product_id = product_id,
        seller_id = seller_id)
        if not rows:
            return False, "Product or seller does not exist."
        inventory_count = rows[0][0]
        if quantity > inventory_count:
            return False, f"Requested quantity exceeds available inventory ({inventory_count})."
        existing_rows = app.db.execute('''
        SELECT *
        FROM CartItem
        WHERE user_id = :user_id AND product_id = :product_id AND seller_id = :seller_id''',
        user_id = user_id,
        product_id = product_id,
        seller_id = seller_id)
        if existing_rows:
            return False, "Product from the same seller is already in your cart."
        app.db.execute('''
        INSERT INTO CartItem (user_id, product_id, seller_id, quantity, saved_for_later)
        VALUES (:user_id, :product_id, :seller_id, :quantity, False)''',
        user_id = user_id,
        product_id = product_id,
        seller_id = seller_id,
        quantity = quantity)
        return True, "Item successfully added to cart."
