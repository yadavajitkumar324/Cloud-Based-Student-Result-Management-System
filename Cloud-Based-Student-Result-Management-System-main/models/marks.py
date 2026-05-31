from . import db
from datetime import datetime

class Marks(db.Model):
    """Marks model"""
    __tablename__ = 'marks'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False, index=True)
    subject_id = db.Column(db.Integer, db.ForeignKey('subjects.id'), nullable=False, index=True)
    marks = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Unique constraint on student_id and subject_id
    __table_args__ = (db.UniqueConstraint('student_id', 'subject_id', name='unique_student_subject'),)
    
    def __repr__(self):
        return f'<Marks student_id={self.student_id} subject_id={self.subject_id}>'
