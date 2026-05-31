# API Documentation

## Base URL
```
http://localhost:5000
```

## Authentication

### Login
**Endpoint**: `POST /login`

**Request**:
```html
Form Data:
- email: string (required)
- password: string (required)
```

**Response**:
- Redirects to `/admin/dashboard` if admin
- Redirects to `/student/dashboard` if student
- Redirects back to login on failure

**Example**:
```bash
curl -X POST http://localhost:5000/login \
  -d "email=admin@example.com&password=admin123"
```

---

### Register (Student)
**Endpoint**: `GET/POST /register`

**GET Response**: Registration form HTML

**POST Request**:
```html
Form Data:
- name: string (required)
- email: string (required, unique)
- password: string (required, min 6 chars)
- confirm_password: string (required)
```

**Response**:
- Creates new student user
- Redirects to login page

---

### Logout
**Endpoint**: `GET /logout`

**Response**:
- Clears session
- Redirects to login page

---

## Admin Routes

### Dashboard
**Endpoint**: `GET /admin/dashboard`

**Authentication**: Required (admin only)

**Response**: Dashboard HTML with statistics
- Total students count
- Total subjects count
- Total marks entries
- Recent students list

---

### Students Management

#### List All Students
**Endpoint**: `GET /admin/students`

**Query Parameters**:
- `page`: integer (optional, default: 1)

**Authentication**: Required (admin only)

**Response**: Students list HTML with pagination

---

#### Add Student Form
**Endpoint**: `GET /admin/add-student`

**Authentication**: Required (admin only)

**Response**: Add student form HTML

---

#### Create Student
**Endpoint**: `POST /admin/add-student`

**Authentication**: Required (admin only)

**Request**:
```html
Form Data:
- roll_number: string (required, unique)
- name: string (required)
- class: string (required)
- email: string (required, unique)
```

**Response**:
- Creates new student
- Redirects to students list

**Example**:
```bash
curl -X POST http://localhost:5000/admin/add-student \
  -d "roll_number=001&name=John Doe&class=10-A&email=john@example.com"
```

---

#### Edit Student Form
**Endpoint**: `GET /admin/edit-student/<student_id>`

**Authentication**: Required (admin only)

**Response**: Edit student form HTML

---

#### Update Student
**Endpoint**: `POST /admin/edit-student/<student_id>`

**Authentication**: Required (admin only)

**Request**:
```html
Form Data:
- name: string (required)
- class: string (required)
- email: string (required)
```

**Response**: Redirects to students list

---

#### Delete Student
**Endpoint**: `POST /admin/delete-student/<student_id>`

**Authentication**: Required (admin only)

**Response**:
- Deletes student and associated data
- Redirects to students list

---

### Subjects Management

#### List All Subjects
**Endpoint**: `GET /admin/subjects`

**Authentication**: Required (admin only)

**Response**: Subjects grid HTML

---

#### Add Subject Form
**Endpoint**: `GET /admin/add-subject`

**Authentication**: Required (admin only)

**Response**: Add subject form HTML

---

#### Create Subject
**Endpoint**: `POST /admin/add-subject`

**Authentication**: Required (admin only)

**Request**:
```html
Form Data:
- subject_name: string (required, unique)
- subject_code: string (required, unique)
- max_marks: integer (optional, default: 100)
```

**Response**:
- Creates new subject
- Redirects to subjects list

---

#### Edit Subject Form
**Endpoint**: `GET /admin/edit-subject/<subject_id>`

**Authentication**: Required (admin only)

**Response**: Edit subject form HTML

---

#### Update Subject
**Endpoint**: `POST /admin/edit-subject/<subject_id>`

**Authentication**: Required (admin only)

**Request**:
```html
Form Data:
- subject_name: string (required)
- subject_code: string (required)
- max_marks: integer (required)
```

**Response**: Redirects to subjects list

---

#### Delete Subject
**Endpoint**: `POST /admin/delete-subject/<subject_id>`

**Authentication**: Required (admin only)

**Response**:
- Deletes subject
- Redirects to subjects list

---

### Marks Management

#### Upload Marks Form
**Endpoint**: `GET /admin/upload-marks`

**Authentication**: Required (admin only)

**Response**: Upload marks form HTML with student and subject dropdowns

---

#### Upload/Update Marks
**Endpoint**: `POST /admin/upload-marks`

**Authentication**: Required (admin only)

**Request**:
```html
Form Data:
- student_id: integer (required)
- subject_id: integer (required)
- marks: float (required, 0 <= marks <= max_marks)
```

**Response**:
- Creates or updates marks entry
- Automatically refreshes result for student
- Redirects back to upload form

**Example**:
```bash
curl -X POST http://localhost:5000/admin/upload-marks \
  -d "student_id=1&subject_id=1&marks=85.5"
```

---

#### View Student Marks
**Endpoint**: `GET /admin/marks/<student_id>`

**Authentication**: Required (admin only)

**Response**: Marks details HTML with:
- Student information
- Result summary (total, percentage, grade)
- Subject-wise marks table
- Progress bars

---

### Result Management

#### Generate/Refresh Results
**Endpoint**: `GET /admin/generate-result`

**Authentication**: Required (admin only)

**Response**:
- Calculates results for all students
- Updates Result table
- Redirects to dashboard

---

## Student Routes

### Dashboard
**Endpoint**: `GET /student/dashboard`

**Authentication**: Required (student only)

**Response**: Student dashboard HTML with:
- Welcome card
- Result summary cards (total, percentage, grade, level)
- Quick action buttons

---

### View Results
**Endpoint**: `GET /student/result`

**Authentication**: Required (student only)

**Response**: Student result page HTML with:
- Student information
- Result summary
- Subject-wise marks table with progress bars
- Grade scale reference

---

### Profile
**Endpoint**: `GET /student/profile`

**Authentication**: Required (student only)

**Response**: Student profile page HTML with:
- Profile card with avatar
- Personal information
- Education information
- Registration date

---

## Error Responses

### 404 Not Found
```json
{
  "message": "Not found"
}
```

### 500 Internal Server Error
```json
{
  "message": "Internal server error"
}
```

### Unauthorized (Missing Login)
- Redirects to `/login` with flash message

### Forbidden (Insufficient Permissions)
- Redirects to dashboard with flash message

---

## Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK |
| 302 | Redirect (Form submission success) |
| 400 | Bad Request |
| 401 | Unauthorized (Not logged in) |
| 403 | Forbidden (No permission) |
| 404 | Not Found |
| 500 | Internal Server Error |

---

## Authentication Flow

```
1. User accesses /login
2. User submits credentials via POST /login
3. System validates email and password
4. If valid:
   - Creates session with user data
   - Redirects to appropriate dashboard
5. If invalid:
   - Shows error message
   - Redirects back to login
```

---

## Request/Response Examples

### Login Request
```bash
POST /login HTTP/1.1
Host: localhost:5000
Content-Type: application/x-www-form-urlencoded

email=admin@example.com&password=admin123
```

### Login Response (Success)
```
HTTP/1.1 302 FOUND
Location: /admin/dashboard
Set-Cookie: session=; Path=/; HttpOnly
```

### Add Student Request
```bash
POST /admin/add-student HTTP/1.1
Host: localhost:5000
Content-Type: application/x-www-form-urlencoded

roll_number=001&name=John%20Doe&class=10-A&email=john@example.com
```

### Upload Marks Request
```bash
POST /admin/upload-marks HTTP/1.1
Host: localhost:5000
Content-Type: application/x-www-form-urlencoded

student_id=1&subject_id=1&marks=85
```

---

## Rate Limiting

Nginx is configured with rate limiting:
- General endpoints: 10 requests/second
- Login endpoint: 5 requests/minute

These can be adjusted in `nginx.conf`

---

## CORS

CORS is not enabled by default. To enable:

```python
# In app.py
from flask_cors import CORS
CORS(app)
```

---

## Caching Headers

Static files include cache headers:
- Cache-Control: public, immutable
- Expires: 30 days

---

## Security Headers

All responses include:
- X-Frame-Options: SAMEORIGIN
- X-Content-Type-Options: nosniff
- X-XSS-Protection: 1; mode=block
- Content-Security-Policy: Configured for Tailwind and Font Awesome

---

## Session Management

- Session timeout: 24 hours
- Session cookie: HttpOnly, Secure (in production)
- Session storage: Server-side (Python session)

---

## Data Validation

### Email Validation
- Must be valid email format
- Must be unique for each user

### Password Validation
- Student registration: minimum 6 characters
- Admin: Set via system (default: admin123)

### Marks Validation
- Must be numeric (float accepted)
- Must be >= 0
- Must be <= subject max_marks

### Roll Number Validation
- Must be unique
- Cannot be changed after creation

---

## Database Constraints

- Email: UNIQUE, INDEX
- Roll Number: UNIQUE, INDEX
- Student-Subject marks: UNIQUE constraint (one entry per student per subject)

---

## Performance Considerations

- Database queries use indexes on frequently queried fields
- Pagination implemented for student list (20 per page)
- Eager loading for relationships where applicable
- Static files served by Nginx with caching

---

## Testing the API

### Using curl

```bash
# Login as admin
curl -X POST http://localhost:5000/login \
  --data "email=admin@example.com&password=admin123" \
  -c cookies.txt

# Get admin dashboard (requires session from login)
curl -X GET http://localhost:5000/admin/dashboard \
  -b cookies.txt

# Add student
curl -X POST http://localhost:5000/admin/add-student \
  --data "roll_number=001&name=John%20Doe&class=10-A&email=john@example.com" \
  -b cookies.txt
```

### Using Python requests

```python
import requests

session = requests.Session()

# Login
response = session.post('http://localhost:5000/login', data={
    'email': 'admin@example.com',
    'password': 'admin123'
})

# Add student
response = session.post('http://localhost:5000/admin/add-student', data={
    'roll_number': '001',
    'name': 'John Doe',
    'class': '10-A',
    'email': 'john@example.com'
})

print(response.status_code)
```

---

## Common Issues

### Session Expired
- Clear cookies and login again
- Session timeout: 24 hours

### Validation Errors
- Check email format
- Check for duplicate email/roll number
- Verify marks are within valid range

### Permission Denied
- Ensure logged in as correct role
- Check redirect to correct dashboard

---

**API Version**: 1.0  
**Last Updated**: 2024
