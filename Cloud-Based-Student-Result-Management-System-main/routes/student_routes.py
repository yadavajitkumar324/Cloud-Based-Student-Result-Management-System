from flask import Blueprint, render_template, session, redirect, url_for
from models import Student, Result, Marks
from routes.auth_routes import login_required
from services.result_service import ResultService

student_bp = Blueprint('student', __name__, url_prefix='/student')

@student_bp.route('/dashboard')
@login_required
def dashboard():
    """Student dashboard"""
    user_id = session.get('user_id')
    student = Student.query.filter_by(user_id=user_id).first()
    
    if not student:
        # Fallback: create or find student by email
        from models import User
        user = User.query.get(user_id)
        if user:
            student = Student.query.filter_by(email=user.email).first()
    
    if not student:
        return redirect(url_for('auth.logout'))
    
    result = ResultService.get_result(student.id)
    
    return render_template('student_dashboard.html', student=student, result=result)

@student_bp.route('/result')
@login_required
def result():
    """View student result"""
    user_id = session.get('user_id')
    student = Student.query.filter_by(user_id=user_id).first()
    
    if not student:
        # Fallback: create or find student by email
        from models import User
        user = User.query.get(user_id)
        if user:
            student = Student.query.filter_by(email=user.email).first()
    
    if not student:
        return redirect(url_for('auth.logout'))
    
    result = ResultService.get_result(student.id)
    marks = Marks.query.filter_by(student_id=student.id).all()
    
    return render_template('student_result.html', student=student, result=result, marks=marks)

@student_bp.route('/profile')
@login_required
def profile():
    """View student profile"""
    user_id = session.get('user_id')
    student = Student.query.filter_by(user_id=user_id).first()
    
    if not student:
        # Fallback: create or find student by email
        from models import User
        user = User.query.get(user_id)
        if user:
            student = Student.query.filter_by(email=user.email).first()
    
    if not student:
        return redirect(url_for('auth.logout'))
    
    return render_template('student_profile.html', student=student)
