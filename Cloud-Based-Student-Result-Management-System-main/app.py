import os
from flask import Flask, session
from dotenv import load_dotenv
from config import config
from models import db
from routes.auth_routes import auth_bp
from routes.admin_routes import admin_bp
from routes.student_routes import student_bp

# Load environment variables
load_dotenv()

def create_app(config_name='development'):
    """Create Flask application"""
    
    app = Flask(__name__)
    
    # Load configuration
    cfg = config.get(config_name) or config['development']
    app.config.from_object(cfg)
    
    # Initialize database
    db.init_app(app)
    
    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(student_bp)
    
    @app.before_request
    def before_request():
        """Make session permanent"""
        session.permanent = True
    
    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 errors"""
        return {'message': 'Not found'}, 404
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 errors"""
        return {'message': 'Internal server error'}, 500
    
    # Create database tables and add default admin
    with app.app_context():
        db.create_all()
        
        # Check if default admin exists
        from models import User
        admin = User.query.filter_by(email='admin@example.com').first()
        if not admin:
            admin = User(
                name='Admin',
                email='admin@example.com',
                role='admin'
            )
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
            print('Default admin user created (admin@example.com / admin123)')
    
    return app

if __name__ == '__main__':
    app = create_app(os.environ.get('FLASK_ENV', 'development'))
    app.run(debug=os.environ.get('DEBUG', True))
