#!/usr/bin/env python3
"""
Database initialization script
Run this after setting up the Flask application to populate initial data
"""

import os
import sys
from app import create_app, db
from models import User, Student, Subject, Marks, Result

def init_database():
    """Initialize database with sample data"""
    
    app = create_app(os.environ.get('FLASK_ENV', 'development'))
    
    with app.app_context():
        print("Creating database tables...")
        db.create_all()
        print("✓ Database tables created")
        
        # Check if default admin exists
        admin = User.query.filter_by(email='admin@example.com').first()
        if not admin:
            print("\nCreating default admin user...")
            admin = User(
                name='Admin',
                email='admin@example.com',
                role='admin'
            )
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
            print("✓ Default admin created")
            print("  Credentials: admin@example.com / admin123")
        else:
            print("✓ Default admin already exists")
        
        # Add sample subjects
        existing_subjects = Subject.query.count()
        if existing_subjects == 0:
            print("\nAdding sample subjects...")
            subjects = [
                Subject(subject_name='Mathematics', subject_code='MATH101', max_marks=100),
                Subject(subject_name='English', subject_code='ENG101', max_marks=100),
                Subject(subject_name='Science', subject_code='SCI101', max_marks=100),
                Subject(subject_name='Social Studies', subject_code='SOC101', max_marks=100),
                Subject(subject_name='Computer Science', subject_code='CS101', max_marks=100),
            ]
            for subject in subjects:
                db.session.add(subject)
            db.session.commit()
            print(f"✓ {len(subjects)} sample subjects added")
        else:
            print(f"✓ {existing_subjects} subjects already exist")
        
        # Add sample students
        existing_students = Student.query.count()
        if existing_students == 0:
            print("\nAdding sample students...")
            students = [
                Student(
                    roll_number='001',
                    name='John Doe',
                    class_name='10-A',
                    email='john@example.com'
                ),
                Student(
                    roll_number='002',
                    name='Jane Smith',
                    class_name='10-A',
                    email='jane@example.com'
                ),
                Student(
                    roll_number='003',
                    name='Robert Johnson',
                    class_name='10-B',
                    email='robert@example.com'
                ),
                Student(
                    roll_number='004',
                    name='Emily Brown',
                    class_name='10-B',
                    email='emily@example.com'
                ),
            ]
            for student in students:
                db.session.add(student)
            db.session.commit()
            print(f"✓ {len(students)} sample students added")
        else:
            print(f"✓ {existing_students} students already exist")
        
        print("\n" + "="*50)
        print("Database initialization complete!")
        print("="*50)
        print("\nYou can now:")
        print("1. Login as admin: admin@example.com / admin123")
        print("2. Add more students and subjects")
        print("3. Upload marks for students")
        print("4. View student results")

if __name__ == '__main__':
    try:
        init_database()
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
