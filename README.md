# StudyFlow – Smart Study Planner

StudyFlow is a simple study-planning web app built with Python, Flask, SQLite, HTML, CSS and JavaScript.

## Features
- Add study tasks with subject, due date and priority
- Mark tasks as completed or pending
- Delete individual tasks or clear completed tasks
- Dashboard with total, completed, pending and progress statistics
- Search tasks and filter by status
- Responsive layout for desktop and mobile

## Run in Visual Studio Code

1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Open Terminal → New Terminal.
4. Create and activate a virtual environment (optional but recommended):

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

5. Install dependencies:
   ```bash
   py -m pip install -r requirements.txt
   ```

6. Start the app:
   ```bash
   py app.py
   ```

7. Open `http://127.0.0.1:5000` in your browser.

The SQLite database `studyflow.db` is created automatically the first time the app runs.

## GitHub
Do not upload your `.venv` folder or personal database if it contains private data. You can add a `.gitignore` containing:

```gitignore
.venv/
__pycache__/
*.pyc
studyflow.db
```
## 📸 Screenshots

![StudyFlow Dashboard](screenshot2.png)
