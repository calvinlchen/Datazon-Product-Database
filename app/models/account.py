from flask import current_app as app
from decimal import Decimal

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

    @staticmethod
    def account_balance_deposit(user_id, amount):
        try:
            if Decimal(amount) <= 0:
                return False, "Deposit amount must be greater than 0."
            if Decimal(amount) >= 10000000:
                return False, "Deposit amount must be less than 10000000"
            app.db.execute('''
            UPDATE Account
            SET balance = balance + :amount
            WHERE user_id = :user_id''', 
            user_id = user_id, 
            amount=Decimal(amount))
            return True, "Deposit successful."
        except Exception as e:
            return False, f"Deposit failed: {e}"

    @staticmethod
    def account_balance_withdrawal(user_id, amount):
        try:
            if Decimal(amount) <= 0:
                return False, "Withdrawl amount must be greater than 0."
            rows = app.db.execute('''
            SELECT balance
            FROM Account
            WHERE user_id = :user_id''', 
            user_id = user_id)
            if not rows:
                return False, "User does not exist."
            current_balance = rows[0][0]
            if Decimal(amount) > current_balance:
                return False, "Insufficient balance."
            app.db.execute('''
            UPDATE Account
            SET balance = balance - :amount
            WHERE user_id = :user_id''', 
            user_id = user_id, 
            amount = Decimal(amount))
            return True, "Withdrawal successful."
        except Exception as e:
            return False, f"Withdrawal failed: {e}"

    @staticmethod
    def update_address(user_id, street, city, state, zip_code, country):
        try:
            if not (street and city and state and zip_code and country):
                return False, "All address fields are required."
            app.db.execute('''
            UPDATE Account
            SET street = :street, city = :city, state = :state, zip_code = :zip_code, country = :country
            WHERE user_id = :user_id''',
            user_id =user_id, 
            street = street, 
            city = city, 
            state = state, 
            zip_code = zip_code,
            country = country)
            return True, "Address updated successfully."
        except Exception as e:
            return False, f"Failed to update address: {e}"
