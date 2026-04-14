# 📊 Student Marks Tracker

A Python Flask web application to track student marks and grades.

## Features
- Add students with marks for 6 subjects
- Auto-calculates average and letter grade (A–F)
- Live stats: total students, class average, top performer, pass rate
- Delete students
- Persistent JSON storage

## Grade Scale
| Grade | Range | Status |
|-------|-------|--------|
| A | 90–100 | Outstanding |
| B | 80–89 | Excellent |
| C | 70–79 | Good |
| D | 60–69 | Average |
| F | Below 60 | Needs Improvement |

---

## 🚀 Deploy on Render (Step-by-Step)

### Step 1 — Push to GitHub
```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/student-marks-app.git
git push -u origin main
```

### Step 2 — Deploy on Render
1. Go to [https://render.com](https://render.com) and sign up/log in
2. Click **"New +"** → **"Web Service"**
3. Connect your GitHub account and select this repository
4. Fill in the settings:
   - **Name**: `student-marks-app`
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
5. Click **"Create Web Service"**
6. Wait ~2 minutes for deployment
7. Your app will be live at: `https://student-marks-app.onrender.com`

---

## 🖥️ Run Locally
```bash
pip install -r requirements.txt
python app.py
# Open http://localhost:5000
```

## Project Structure
```
student-marks-app/
├── app.py              # Flask backend + REST API
├── templates/
│   └── index.html      # Frontend UI
├── requirements.txt    # Python dependencies
├── render.yaml         # Render deployment config
└── README.md
```
