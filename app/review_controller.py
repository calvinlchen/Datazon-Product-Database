from flask import Blueprint, request, render_template, jsonify
from .models.review import Review
from . import limiter  # Import limiter from the __init__.py module

bp = Blueprint('review_controller', __name__)

@bp.route('/social', methods=["GET"])
def review():
    user_id = request.args.get('user_id')
    get_count = request.args.get('get_count')
    order_by = request.args.get('sort_type')
    current_user_id = 1 # get_current_user_id() TODO: REPLACE WITH the method to get the current logged-in user’s ID

    reviews_with_upvote_status = []
    if user_id and get_count and order_by:
        reviews = Review.review_get_userid(int(user_id), int(get_count), order_by)
        # Check if the current user has upvoted each review
        for review in reviews:
            has_upvoted = Review.check_if_upvoted(current_user_id, review.user_id, review.reviewed_id, review.review_type)
            reviews_with_upvote_status.append((review, has_upvoted))

    return render_template('review.html', reviews=reviews_with_upvote_status)

# Endpoint for upvoting
@bp.route('/social/upvote', methods=["POST"])
@limiter.limit("100 per minute")  # Limit to 120 requests per minute per IP
def add_upvote():
    data = request.get_json()
    reviewer_id = data.get('reviewer_id')
    reviewed_id = data.get('reviewed_id')
    review_type = data.get('review_type')
    upvoter_id = 1 # get_current_user_id() TODO: REPLACE WITH the method to get the current logged-in user’s ID

    if reviewer_id and reviewed_id and review_type:
        Review.check_then_add_upvote(upvoter_id, reviewer_id, reviewed_id, review_type)
        return jsonify(success=True, message="Upvote added"), 200
    return jsonify(success=False, message="Invalid data"), 400

# Endpoint for removing an upvote
@bp.route('/social/remove_upvote', methods=["POST"])
@limiter.limit("100 per minute")  # Limit to 1 requests per minute per IP
def remove_upvote():
    data = request.get_json()
    reviewer_id = data.get('reviewer_id')
    reviewed_id = data.get('reviewed_id')
    review_type = data.get('review_type')
    upvoter_id = 1 # get_current_user_id() TODO: REPLACE WITH the method to get the current logged-in user’s ID

    if reviewer_id and reviewed_id and review_type:
        Review.check_then_remove_upvote(upvoter_id, reviewer_id, reviewed_id, review_type)
        return jsonify(success=True, message="Upvote removed"), 200
    return jsonify(success=False, message="Invalid data"), 400
