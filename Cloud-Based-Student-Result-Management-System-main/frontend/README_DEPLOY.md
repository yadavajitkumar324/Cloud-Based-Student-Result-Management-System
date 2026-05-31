Frontend deployment (Vercel)

- This folder contains a minimal static frontend (`index.html`) that links to the Flask backend.
- Before deploying to Vercel, edit `index.html` and replace the placeholder backend URL `https://your-render-backend.onrender.com` with your Render service URL.

Deploy to Vercel (simple steps):

1. Create a new project on Vercel and select this Git repository.
2. Ensure the project root contains `vercel.json` (this repo has it). Vercel will serve files from `/frontend`.
3. (Optional) If you prefer a custom domain, configure it in the Vercel dashboard.

Backend deployment (Render)

- The backend is a Flask app in the repository root. The repo includes `requirements.txt` and a `Procfile`.
- On Render create a new Web Service (Python):
  - Build command: `pip install -r requirements.txt`
  - Start command: `gunicorn wsgi:app`
  - Set environment variables: `SECRET_KEY`, `DATABASE_URL` (if using MySQL/Postgres), or leave blank to use the default SQLite file.

Notes
- This static frontend is intentionally minimal. If you want a single-page app (React/Vue) that calls API endpoints, I can scaffold that and wire environment-based backend URLs for you.
