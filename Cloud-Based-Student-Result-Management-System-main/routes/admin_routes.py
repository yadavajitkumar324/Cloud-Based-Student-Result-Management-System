from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from models import db, User, Student, Subject, Marks
from services.result_service import ResultService
from routes.auth_routes import admin_required

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/dashboard')
@admin_required
def dashboard():
    """Admin dashboard"""
    total_students = Student.query.count()
    total_subjects = Subject.query.count()
    total_marks_entries = Marks.query.count()
    
    # Get recent students
    recent_students = Student.query.order_by(Student.created_at.desc()).limit(10).all()
    
    return render_template('admin_dashboard.html', 
                         total_students=total_students,
                         total_subjects=total_subjects,
                         total_marks_entries=total_marks_entries,
                         recent_students=recent_students)

@admin_bp.route('/students')
@admin_required
def students():
    """View all students"""
    page = request.args.get('page', 1, type=int)
    students_list = Student.query.paginate(page=page, per_page=20)
    return render_template('students_list.html', students=students_list)

@admin_bp.route('/add-student', methods=['GET', 'POST'])
@admin_required
def add_student():
    """Add a new student"""
    if request.method == 'POST':
        roll_number = request.form.get('roll_number', '').strip()
        name = request.form.get('name', '').strip()
        class_name = request.form.get('class', '').strip()
        email = request.form.get('email', '').strip()
        
        # Validation
        if not all([roll_number, name, class_name, email]):
            flash('All fields are required', 'danger')
            return redirect(url_for('admin.add_student'))
        
        if Student.query.filter_by(roll_number=roll_number).first():
            flash('Roll number already exists', 'danger')
            return redirect(url_for('admin.add_student'))
        
        if Student.query.filter_by(email=email).first():
            flash('Email already exists', 'danger')
            return redirect(url_for('admin.add_student'))
        
        # Create student
        student = Student(
            roll_number=roll_number,
            name=name,
            class_name=class_name,
            email=email
        )
        
        db.session.add(student)
        db.session.commit()
        
        flash(f'Student {name} added successfully', 'success')
        return redirect(url_for('admin.students'))
    
    return render_template('add_student.html')

@admin_bp.route('/edit-student/<int:student_id>', methods=['GET', 'POST'])
@admin_required
def edit_student(student_id):
    """Edit student"""
    student = Student.query.get_or_404(student_id)
    
    if request.method == 'POST':
        student.name = request.form.get('name', '').strip()
        student.class_name = request.form.get('class', '').strip()
        student.email = request.form.get('email', '').strip()
        
        db.session.commit()
        flash(f'Student {student.name} updated successfully', 'success')
        return redirect(url_for('admin.students'))
    
    return render_template('edit_student.html', student=student)

@admin_bp.route('/delete-student/<int:student_id>', methods=['POST'])
@admin_required
def delete_student(student_id):
    """Delete student"""
    student = Student.query.get_or_404(student_id)
    student_name = student.name
    
    db.session.delete(student)
    db.session.commit()
    
    flash(f'Student {student_name} deleted successfully', 'success')
    return redirect(url_for('admin.students'))

@admin_bp.route('/subjects')
@admin_required
def subjects():
    """View all subjects"""
    subjects_list = Subject.query.all()
    return render_template('subjects_list.html', subjects=subjects_list)

@admin_bp.route('/add-subject', methods=['GET', 'POST'])
@admin_required
def add_subject():
    """Add a new subject"""
    if request.method == 'POST':
        subject_name = request.form.get('subject_name', '').strip()
        subject_code = request.form.get('subject_code', '').strip()
        max_marks = request.form.get('max_marks', '100')
        
        # Validation
        if not subject_name or not subject_code:
            flash('Subject name and code are required', 'danger')
            return redirect(url_for('admin.add_subject'))
        
        if Subject.query.filter_by(subject_name=subject_name).first():
            flash('Subject already exists', 'danger')
            return redirect(url_for('admin.add_subject'))
        
        # Create subject
        subject = Subject(
            subject_name=subject_name,
            subject_code=subject_code,
            max_marks=int(max_marks) if max_marks.isdigit() else 100
        )
        
        db.session.add(subject)
        db.session.commit()
        
        flash(f'Subject {subject_name} added successfully', 'success')
        return redirect(url_for('admin.subjects'))
    
    return render_template('add_subject.html')

@admin_bp.route('/edit-subject/<int:subject_id>', methods=['GET', 'POST'])
@admin_required
def edit_subject(subject_id):
    """Edit subject"""
    subject = Subject.query.get_or_404(subject_id)
    
    if request.method == 'POST':
        subject.subject_name = request.form.get('subject_name', '').strip()
        subject.subject_code = request.form.get('subject_code', '').strip()
        subject.max_marks = int(request.form.get('max_marks', '100'))
        
        db.session.commit()
        flash(f'Subject {subject.subject_name} updated successfully', 'success')
        return redirect(url_for('admin.subjects'))
    
    return render_template('edit_subject.html', subject=subject)

@admin_bp.route('/delete-subject/<int:subject_id>', methods=['POST'])
@admin_required
def delete_subject(subject_id):
    """Delete subject"""
    subject = Subject.query.get_or_404(subject_id)
    subject_name = subject.subject_name
    
    db.session.delete(subject)
    db.session.commit()
    
    flash(f'Subject {subject_name} deleted successfully', 'success')
    return redirect(url_for('admin.subjects'))

@admin_bp.route('/upload-marks', methods=['GET', 'POST'])
@admin_required
def upload_marks():
    """Upload marks for students"""
    if request.method == 'POST':
        student_id = request.form.get('student_id')
        subject_id = request.form.get('subject_id')
        marks = request.form.get('marks')
        
        # Validation
        if not all([student_id, subject_id, marks]):
            flash('All fields are required', 'danger')
            return redirect(url_for('admin.upload_marks'))
        
        try:
            marks = float(marks)
        except ValueError:
            flash('Marks must be a number', 'danger')
            return redirect(url_for('admin.upload_marks'))
        
        student = Student.query.get(student_id)
        subject = Subject.query.get(subject_id)
        
        if not student or not subject:
            flash('Invalid student or subject', 'danger')
            return redirect(url_for('admin.upload_marks'))
        
        if marks < 0 or marks > subject.max_marks:
            flash(f'Marks must be between 0 and {subject.max_marks}', 'danger')
            return redirect(url_for('admin.upload_marks'))
        
        # Check if marks already exist
        mark_entry = Marks.query.filter_by(student_id=student_id, subject_id=subject_id).first()
        
        if mark_entry:
            mark_entry.marks = marks
            flash(f'Marks updated for {student.name} in {subject.subject_name}', 'success')
        else:
            mark_entry = Marks(student_id=student_id, subject_id=subject_id, marks=marks)
            db.session.add(mark_entry)
            flash(f'Marks added for {student.name} in {subject.subject_name}', 'success')
        
        db.session.commit()
        
        # Refresh result for this student
        ResultService.save_result(student_id)
        
        return redirect(url_for('admin.upload_marks'))
    
    students = Student.query.all()
    subjects = Subject.query.all()
    
    return render_template('upload_marks.html', students=students, subjects=subjects)

@admin_bp.route('/marks/<int:student_id>')
@admin_required
def view_marks(student_id):
    """View marks for a student"""
    student = Student.query.get_or_404(student_id)
    marks = Marks.query.filter_by(student_id=student_id).all()
    result = ResultService.get_result(student_id)
    
    return render_template('view_marks.html', student=student, marks=marks, result=result)

@admin_bp.route('/generate-result')
@admin_required
def generate_result():
    """Generate/refresh results for all students"""
    try:
        ResultService.refresh_all_results()
        flash('Results generated successfully', 'success')
    except Exception as e:
        flash(f'Error generating results: {str(e)}', 'danger')
    
    return redirect(url_for('admin.dashboard'))
