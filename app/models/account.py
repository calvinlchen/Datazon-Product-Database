from flask import current_app as app

class Account:
    def __init__(self, user_id, email, password, full_name, balance, is_seller, street, city, state, zip_code, country):
        self.user_id = user_id
        self.email = email
        self.password = password
        self.full_name = full_name
        self.balance = balance
        self.is_seller = is_seller
        self.street = street
        self.city = city
        self.state = state
        self.zip_code = zip_code
        self.country = country

    @staticmethod
    def account_get_userid(user_id):
        rows = app.db.execute('''
        SELECT user_id, email, password, full_name, balance, is_seller, street, city, state, zip_code, country
        FROM Account
        WHERE user_id = :user_id''',
        user_id = user_id)
        return [Account(*row) for row in rows] if rows else []
