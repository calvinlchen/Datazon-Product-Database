from flask import Blueprint, request, render_template
from .models.review import Review

bp = Blueprint('review_controller', __name__)

@bp.route('/social', methods = ["GET"])
def review():
    user_id = request.args.get('user_id')
    reviews = []
    if user_id:
        reviews = Review.review_get_userid(int(user_id), get_count = 5)

    return render_template('review.html', reviews = reviews)
