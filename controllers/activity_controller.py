from flask import Blueprint, render_template
from flask_login import login_required, current_user
from models.activity_model import Activity

activity_bp = Blueprint('activity', __name__)

@activity_bp.route('/')
@login_required
def dashboard():
    activities = Activity.query.filter_by(user_id=current_user.id).all()
    return render_template('dashboard.html', activities=activities)