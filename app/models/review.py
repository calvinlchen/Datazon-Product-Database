from flask import current_app as app

class Review:
    def __init__(self, user_id, reviewed_id, name, rating, datetime, title, description, upvote_count, edited_on, review_type):
        self.user_id = user_id
        self.reviewed_id = reviewed_id
        self.name = name
        self.rating = rating                # int between 0 through 9 (representing 0.5 through 5.0 stars, in half-star increments)
        self.datetime = datetime
        self.title = title
        self.description = description
        self.upvote_count = upvote_count
        self.edited_on = edited_on          # datetime format
        self.review_type = review_type      # review_type is a string: either 'Product' or 'Seller'

    @staticmethod
    def review_get_userid(user_id, get_count, order_by='datetime'):
        if order_by == 'upvote_count':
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
        
            ORDER BY upvote_count DESC
            LIMIT :get_count''',
            user_id=user_id,
            get_count=get_count)
        else:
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
    
    @staticmethod
    def create_product_review(user_id, product_id, rating, title, description):
        app.db.execute('''
            INSERT INTO ProductReviews (user_id, product_id, rating, title, description, upvote_count)
            VALUES (:user_id_value, :product_id_value, :rating_value, :title_value, :description_value, 0);
        ''',
        user_id_value=user_id,
        product_id_value=product_id,
        rating_value=rating,
        title_value=title,
        description_value=description)
        return
    
    @staticmethod
    def create_seller_review(user_id, seller_id, rating, title, description):
        app.db.execute('''
            INSERT INTO SellerReviews (user_id, seller_id, rating, title, description, upvote_count)
            VALUES (:user_id_value, :seller_id_value, :rating_value, :title_value, :description_value, 0);
        ''',
        user_id_value=user_id,
        seller_id_value=seller_id,
        rating_value=rating,
        title_value=title,
        description_value=description)
        return
    
    @staticmethod
    def delete_product_review(user_id, product_id):
        app.db.execute('''
            DELETE FROM ProductReviews
                WHERE ProductReviews.user_id = :user_id_value
                    AND ProductReviews.product_id = :product_id_value;
        ''',
        user_id_value=user_id,
        product_id_value=product_id)
        return
    
    @staticmethod
    def delete_seller_review(user_id, seller_id):
        app.db.execute('''
            DELETE FROM SellerReviews
                WHERE SellerReviews.user_id = :user_id_value
                    AND SellerReviews.seller_id = :seller_id_value;
        ''',
        user_id_value=user_id,
        seller_id_value=seller_id)
        return
    
    @staticmethod
    def upvote_product_review(reviewer_id, product_id, upvoter_id, downvote=False):
        if downvote is False:
            app.db.execute('''
                UPDATE ProductReviews
                    SET upvote_count = upvote_count + 1
                    WHERE user_id = :reviewer_id_value
                        AND product_id = :product_id_value;
            ''',
            reviewer_id_value=reviewer_id,
            product_id_value=product_id)

            app.db.execute(
                '''
                INSERT INTO ProductReviewUpvote(reviewer_id, product_id, upvoter_id)
                VALUES (:reviewer_id, :product_id, :upvoter_id);
                ''',
                reviewer_id=reviewer_id,
                product_id=product_id,
                upvoter_id=upvoter_id
            )
        else:
            app.db.execute('''
                UPDATE ProductReviews
                    SET upvote_count = upvote_count - 1
                    WHERE user_id = :reviewer_id_value
                        AND product_id = :product_id_value
                        AND upvote_count > 0;
            ''',
            reviewer_id_value=reviewer_id,
            product_id_value=product_id)
        return
    
    @staticmethod
    def upvote_seller_review(reviewer_id, seller_id, upvoter_id, downvote=False):
        if downvote is False:
            app.db.execute('''
                UPDATE SellerReviews
                    SET upvote_count = upvote_count + 1
                    WHERE user_id = :reviewer_id_value
                        AND seller_id = :seller_id_value;
            ''',
            reviewer_id_value=reviewer_id,
            seller_id_value=seller_id)

            app.db.execute(
                '''
                INSERT INTO SellerReviewUpvote(reviewer_id, seller_id, upvoter_id)
                VALUES (:reviewer_id, :seller_id, :upvoter_id);
                ''',
                reviewer_id=reviewer_id,
                seller_id=seller_id,
                upvoter_id=upvoter_id
            )
        else:
            app.db.execute('''
                UPDATE SellerReviews
                    SET upvote_count = upvote_count - 1
                    WHERE user_id = :reviewer_id_value
                        AND seller_id = :seller_id_value
                        AND upvote_count > 0;
            ''',
            reviewer_id_value=reviewer_id,
            seller_id_value=seller_id)
        return
    
    @staticmethod
    def remove_upvote_product_review(reviewer_id, product_id, upvoter_id, remove_downvote=False):
        if remove_downvote is False:
            app.db.execute('''
                UPDATE ProductReviews
                    SET upvote_count = upvote_count - 1
                    WHERE user_id = :reviewer_id_value
                        AND product_id = :product_id_value;
            ''',
            reviewer_id_value=reviewer_id,
            product_id_value=product_id)
            
            app.db.execute('''
                DELETE FROM ProductReviewUpvote P
                    WHERE P.upvoter_id = :upvoter_id
                        AND P.reviewer_id = :reviewer_id
                        AND P.product_id = :product_id;
            ''',
            upvoter_id=upvoter_id,
            reviewer_id=reviewer_id,
            product_id=product_id)
        else:
            app.db.execute('''
                UPDATE ProductReviews
                    SET upvote_count = upvote_count + 1
                    WHERE user_id = :reviewer_id_value
                        AND product_id = :product_id_value
                        AND upvote_count > 0;
            ''',
            reviewer_id_value=reviewer_id,
            product_id_value=product_id)
        return
    
    @staticmethod
    def remove_upvote_seller_review(reviewer_id, seller_id, upvoter_id, remove_downvote=False):
        if remove_downvote is False:
            app.db.execute('''
                UPDATE SellerReviews
                    SET upvote_count = upvote_count - 1
                    WHERE user_id = :reviewer_id_value
                        AND seller_id = :seller_id_value;
            ''',
            reviewer_id_value=reviewer_id,
            seller_id_value=seller_id)
            
            app.db.execute('''
                DELETE FROM SellerReviewUpvote S
                    WHERE S.upvoter_id = :upvoter_id
                        AND S.reviewer_id = :reviewer_id
                        AND S.seller_id = :seller_id;
            ''',
            upvoter_id=upvoter_id,
            reviewer_id=reviewer_id,
            seller_id=seller_id)
        else:
            app.db.execute('''
                UPDATE SellerReviews
                    SET upvote_count = upvote_count + 1
                    WHERE user_id = :reviewer_id_value
                        AND seller_id = :seller_id_value
                        AND upvote_count > 0;
            ''',
            reviewer_id_value=reviewer_id,
            seller_id_value=seller_id)
        return

    @staticmethod
    def check_if_upvoted(upvoter_id, reviewer_id, reviewed_id, review_type):
        if review_type == "Product":
            result = app.db.execute(
                '''
                SELECT P.upvoter_id
                FROM ProductReviewUpvote P
                WHERE P.upvoter_id = :upvoter_id
                    AND P.reviewer_id = :reviewer_id
                    AND P.product_id = :reviewed_id;
                ''',
                upvoter_id=upvoter_id,
                reviewer_id=reviewer_id,
                reviewed_id=reviewed_id
            )
        else:
            result = app.db.execute(
                '''
                SELECT S.upvoter_id
                FROM SellerReviewUpvote S
                WHERE S.upvoter_id = :upvoter_id
                    AND S.reviewer_id = :reviewer_id
                    AND S.seller_id = :reviewed_id;
                ''',
                upvoter_id=upvoter_id,
                reviewer_id=reviewer_id,
                reviewed_id=reviewed_id
            )
        return bool(result)
    
    @staticmethod
    def check_then_add_upvote(upvoter_id, reviewer_id, reviewed_id, review_type):
        if Review.check_if_upvoted(upvoter_id, reviewer_id, reviewed_id, review_type) is True:
            return
        if review_type == "Product":
            Review.upvote_product_review(reviewer_id, reviewed_id, upvoter_id)
        else:
            Review.upvote_seller_review(reviewer_id, reviewed_id, upvoter_id)

    @staticmethod
    def check_then_remove_upvote(upvoter_id, reviewer_id, reviewed_id, review_type):
        if Review.check_if_upvoted(upvoter_id, reviewer_id, reviewed_id, review_type) is False:
            return
        if review_type == "Product":
            Review.remove_upvote_product_review(reviewer_id, reviewed_id, upvoter_id)
        else:
            Review.remove_upvote_seller_review(reviewer_id, reviewed_id, upvoter_id)
