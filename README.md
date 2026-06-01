# ScanStrike 🎯
### SOC + VAPT Automated Scanning & Reporting Platform

> Built by **Nirvaan Katyal** (Backend) & **Muskan** (Frontend)

---

## 📌 Project Overview

ScanStrike is a web-based VAPT (Vulnerability Assessment & Penetration Testing) platform that:
- Runs automated scans (port scan, service detection, CVE lookup)
- Displays results on a live SOC-style dashboard
- Generates downloadable vulnerability reports (PDF)
- Tracks scan history and severity trends

---

## 🗂️ Folder Structure

```
scanstrike/
├── backend/                  ← Nirvaan's zone
│   ├── app/
│   │   ├── __init__.py
│   │   ├── routes/
│   │   │   ├── scan.py       # Scan trigger & status endpoints
│   │   │   └── report.py     # Report generation endpoints
│   │   ├── models/
│   │   │   └── scan_result.py
│   │   ├── services/
│   │   │   ├── scanner.py    # Core Nmap/socket scanning logic
│   │   │   └── cve_lookup.py # NVD API integration
│   │   └── utils/
│   │       └── helpers.py
│   ├── tests/
│   ├── run.py
│   ├── config.py
│   └── requirements.txt
│
├── frontend/                 ← Muskan's zone
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css     # Dark terminal theme
│   │   ├── js/
│   │   │   ├── dashboard.js  # Live scan results rendering
│   │   │   ├── scanner.js    # Trigger scan, poll status
│   │   │   └── charts.js     # Severity chart (Chart.js)
│   │   └── assets/
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html        # Home / Scan launcher
│   │   ├── dashboard.html    # Live results dashboard
│   │   └── report.html       # Report viewer
│   └── README_frontend.md
│
├── docs/
│   └── architecture.md
├── .gitignore
├── .env.example
└── README.md
```

---

## 👥 Roles

| Task | Owner |
|---|---|
| Flask app, APIs, scanning engine | Nirvaan |
| Nmap integration, CVE lookup | Nirvaan |
| Database models (SQLite/MongoDB) | Nirvaan |
| PDF report generation | Nirvaan |
| HTML/CSS dashboard UI | Muskan |
| JS scan trigger & live polling | Muskan |
| Chart.js severity graphs | Muskan |
| Responsive layout & UX | Muskan |

---

## ⚙️ Tech Stack

- **Backend:** Python 3.11, Flask, python-nmap, SQLite (or MongoDB)
- **Frontend:** HTML5, CSS3, Vanilla JS, Chart.js
- **Reports:** ReportLab (PDF generation)
- **CVE Data:** NVD API (nvd.nist.gov)
- **Auth:** JWT + bcrypt (planned)
- **Deployment:** Render / Railway

---

## 🚀 Local Setup (Both Members)

### 1. Clone the repo
```bash
git clone https://github.com/muskan-username/scanstrike.git
cd scanstrike
```

### 2. Backend setup (Nirvaan)
```bash
cd backend
python -m venv venv
source venv/bin/activate        # Mac/Linux
# venv\Scripts\activate         # Windows
pip install -r requirements.txt
cp ../.env.example .env         # fill in values
python run.py
```

### 3. Frontend (Muskan)
- Open `frontend/templates/index.html` in browser, OR
- Flask will serve templates automatically once backend is running at `http://localhost:5000`

---

## 🌿 Branch Strategy

```
main          ← stable, protected
dev           ← integration branch
backend/dev   ← Nirvaan works here
frontend/dev  ← Muskan works here
```

### Workflow
1. Always branch off `dev`
2. Work in your branch
3. PR → `dev` when feature complete
4. `dev` → `main` for releases

---

## 📡 API Endpoints (Nirvaan will build)

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/scan/start` | Start a new scan |
| GET | `/api/scan/status/<id>` | Poll scan status |
| GET | `/api/scan/results/<id>` | Get full results |
| GET | `/api/report/<id>` | Download PDF report |
| GET | `/api/history` | All past scans |

---

## 🔐 .env Variables

```
FLASK_ENV=development
SECRET_KEY=your_secret_key
NVD_API_KEY=your_nvd_api_key
MONGO_URI=mongodb+srv://...    # optional
```
