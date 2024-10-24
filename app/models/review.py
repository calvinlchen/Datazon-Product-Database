from flask import current_app as app

class Review:
    def __init__(self, user_id, reviewed_id, name, rating, datetime, title, description, upvote_count, edited_on, review_type):
        self.user_id = user_id
        self.reviewed_id = reviewed_id
        self.name = name
        self.rating = rating
        self.datetime = datetime
        self.title = title
        self.description = description
        self.upvote_count = upvote_count
        self.edited_on = edited_on
        self.review_type = review_type

    @staticmethod
    def review_get_userid(user_id, get_count):
        rows = app.db.execute('''
        SELECT PR.user_id, PR.product_id AS reviewed_id, P.product_name AS name, PR.rating, PR.datetime, PR.title, PR.description, PR.upvote_count, PR.edited_on, 'Product' AS review_type
        FROM ProductReviews PR
        JOIN Product P ON PR.product_id = P.product_ID
        WHERE PR.user_id = :user_id
    
        UNION ALL
    
        SELECT SR.user_id, SR.seller_id AS reviewed_id, A.full_name AS name, SR.rating, SR.datetime, SR.title, SR.description, SR.upvote_count, SR.edited_on, 'Seller' AS review_type
        FROM SellerReviews SR
        JOIN Account A ON SR.seller_id = A.user_id
        WHERE SR.user_id = :user_id
    
        ORDER BY datetime DESC
        LIMIT :get_count''',
        user_id=user_id,
        get_count=get_count)
        return [Review(*row) for row in rows] if rows else []
