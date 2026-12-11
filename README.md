# DTI412 Smart Internship Management System — Parts 1–7 + Challenges A–D

Built from the teacher's Lab 05 direction manual and the classmate screenshot reference. Includes custom user model, authentication, Groups/RBAC, .env, Git, registration, profile, role-based dashboards, internship request submission and lecturer/admin review.

## Setup in Windows / VS Code
1. Extract ZIP and open the extracted folder in VS Code.
2. Terminal → New Terminal:
```powershell
python -m venv venv
venv\\Scripts\\Activate.ps1
```
If activation is blocked:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
venv\\Scripts\\Activate.ps1
```
3. Install:
```powershell
python -m pip install -r requirements.txt
```
4. Create database and admin (custom user model is already configured before migrations):
```powershell
python manage.py makemigrations accounts
python manage.py migrate
python manage.py createsuperuser
```
5. Run:
```powershell
python manage.py runserver
```
Open http://127.0.0.1:8000/

## Create roles
Stop server with Ctrl+C, then:
```powershell
python manage.py shell
```
At the Python prompt:
```python
from django.contrib.auth.models import Group
Group.objects.get_or_create(name="Student")
Group.objects.get_or_create(name="Lecturer")
Group.objects.get_or_create(name="Admin")
exit()
```
New student registrations are automatically assigned to Student. Assign Lecturer/Admin groups to users in Django Admin → Users → Groups.

## Main pages
/login/ login; /register/ student registration; /dashboard/ role-based dashboard; /profile/ profile; /internship-requests/ own requests for students and all requests for lecturer/admin; /internship-requests/new/ new student request; /lecturer/ lecturer-only dashboard; /admin/ Django admin.

## Test
1. Log in with the superuser: Admin workspace.
2. Register a student, log in, submit a request and see it under My Internship Requests.
3. In /admin/, assign a separate user to Lecturer group.
4. Log in as lecturer, open Internship Requests and test Approve/Reject.
5. Log in as student: only their own requests are visible.
6. A student visiting /lecturer/ should receive 403 Access Denied.

## GitHub
If using a brand-new repo:
```powershell
git init
git status
git add .
git status
git commit -m "DTI412 Smart Internship System"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/internship-system.git
git push -u origin main
```
If you already have a repo and remote from the previous ZIP, do not repeat git init or git remote add. Update files, then:
```powershell
git add .
git commit -m "Add role dashboards and internship request features"
git push
```
Never upload .env or venv. Both are excluded by .gitignore.

## Teacher's submission screenshots (manual page 8)
1. Django server running. 2. Django Admin CustomUser table. 3. Successful login/dashboard. 4. RBAC 403 access denied. 5. GitHub repository root and commit history.
