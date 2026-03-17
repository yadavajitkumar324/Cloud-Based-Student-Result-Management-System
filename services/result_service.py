from models import db, Marks, Subject, Result, Student

class ResultService:
    """Service for calculating and managing results"""
    
    @staticmethod
    def calculate_result(student_id):
        """
        Calculate result for a student
        Returns: Result object with total_marks, percentage, and grade
        """
        student = Student.query.get(student_id)
        if not student:
            return None
        
        # Get all marks for the student
        marks = Marks.query.filter_by(student_id=student_id).all()
        
        if not marks:
            return None
        
        # Calculate total marks
        total_marks = sum(mark.marks for mark in marks)
        
        # Calculate total possible marks
        subjects = Subject.query.all()
        total_possible = sum(subject.max_marks for subject in subjects)
        
        # Calculate percentage
        percentage = (total_marks / total_possible * 100) if total_possible > 0 else 0
        percentage = round(percentage, 2)
        
        # Determine grade
        grade = ResultService.calculate_grade(percentage)
        
        return {
            'total_marks': total_marks,
            'percentage': percentage,
            'grade': grade
        }
    
    @staticmethod
    def calculate_grade(percentage):
        """
        Calculate grade based on percentage
        A: 90+
        B: 80-89
        C: 70-79
        D: 60-69
        F: below 60
        """
        if percentage >= 90:
            return 'A'
        elif percentage >= 80:
            return 'B'
        elif percentage >= 70:
            return 'C'
        elif percentage >= 60:
            return 'D'
        else:
            return 'F'
    
    @staticmethod
    def save_result(student_id):
        """Save result to database"""
        result_data = ResultService.calculate_result(student_id)
        
        if not result_data:
            return None
        
        # Check if result already exists
        result = Result.query.filter_by(student_id=student_id).first()
        
        if result:
            # Update existing result
            result.total_marks = result_data['total_marks']
            result.percentage = result_data['percentage']
            result.grade = result_data['grade']
        else:
            # Create new result
            result = Result(
                student_id=student_id,
                total_marks=result_data['total_marks'],
                percentage=result_data['percentage'],
                grade=result_data['grade']
            )
            db.session.add(result)
        
        db.session.commit()
        return result
    
    @staticmethod
    def refresh_all_results():
        """Refresh all student results"""
        students = Student.query.all()
        for student in students:
            ResultService.save_result(student.id)
    
    @staticmethod
    def get_result(student_id):
        """Get result for a student"""
        return Result.query.filter_by(student_id=student_id).first()
