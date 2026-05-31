# ScanStrike Frontend — Muskan's Notes

## My Files
- `templates/` — All HTML pages (Jinja2 templates served by Flask)
- `static/css/style.css` — Full dark terminal theme
- `static/js/scanner.js` — Scan trigger + status polling
- `static/js/charts.js` — Chart.js severity doughnut
- `static/js/dashboard.js` — Dashboard data loading

## API Endpoints I Connect To (Nirvaan builds these)
| Endpoint | Used In |
|---|---|
| POST /api/scan/start | scanner.js |
| GET /api/scan/status/id | scanner.js |
| GET /api/history | dashboard.js, scanner.js, report.html |
| GET /api/report/id | report.html |

## My Git Workflow
git checkout frontend/dev
git pull origin frontend/dev
git add .
git commit -m "feat: describe what you did"
git push origin frontend/dev
