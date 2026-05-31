from app import create_app

# Create WSGI app for production servers (Render/Gunicorn)
app = create_app('production')
