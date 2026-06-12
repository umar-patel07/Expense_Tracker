# 💰 SpendWise — Expense Tracker with Analytics

A full-stack personal finance tracker built with **Python Flask**, **SQLite**, and **Chart.js**.  
Track income & expenses, visualize spending patterns, and analyze monthly trends.

---

## 🚀 Features

- Add income and expense transactions with categories, date, and notes
- Delete transactions
- Monthly filter — switch between any of the last 12 months
- **3 analytics charts:**
  - Daily income vs expense line chart
  - Expense breakdown by category (doughnut chart)
  - 6-month income vs expense bar chart
- Live balance in the sidebar
- Clean, responsive UI

---

## 🛠️ Tech Stack

| Layer    | Technology              |
|----------|------------------------|
| Backend  | Python, Flask          |
| Database | SQLite + SQLAlchemy ORM|
| Frontend | HTML, CSS, JavaScript  |
| Charts   | Chart.js v4            |

---

## ⚙️ Setup & Run

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/expense-tracker.git
cd expense-tracker
```

### 2. Create virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
python app.py
```

### 5. Open in browser
```
http://localhost:5000
```

The SQLite database (`expenses.db`) is created automatically on first run. No extra setup needed.

---

## 📁 Project Structure

```
expense-tracker/
│
├── app.py                  # Flask app — routes, models, API
├── requirements.txt        # Python dependencies
│
├── templates/
│   └── dashboard.html      # Main UI template (Jinja2)
│
└── static/
    ├── css/style.css       # All styling
    └── js/app.js           # Charts + modal logic
```

---

## 🎤 Interview Talking Points

**"Tell me about this project."**
> "SpendWise is a personal expense tracker I built using Flask and SQLite. It lets users log income and expense transactions, categorize them, and view spending patterns through three Chart.js visualizations — a daily trend line chart, a category breakdown doughnut chart, and a 6-month comparison bar chart."

**"Why Flask and SQLite instead of a bigger stack?"**
> "For a project of this scope, Flask is lightweight and lets me show clean MVC-style separation. SQLite is perfect for a single-user app — zero configuration, file-based, and SQLAlchemy ORM keeps the queries clean and readable."

**"How does the database work?"**
> "I used SQLAlchemy as the ORM. There's one `Transaction` model with fields: title, amount, type (income/expense), category, date, and note. SQLAlchemy maps this to an SQLite table automatically when the app starts."

**"How did you build the analytics?"**
> "The charts are powered by a `/api/analytics` endpoint that returns JSON — the daily totals per day, category-wise expense totals, and 6-month aggregates. The frontend fetches this via `fetch()` and renders it using Chart.js."

**"What would you improve with more time?"**
> "I'd add user authentication so multiple users can track independently, a budget-setting feature per category, and export to CSV/PDF. I'd also consider PostgreSQL if deploying for multiple users."

---

## 📸 Screenshots

> Add screenshots here after running the app locally.

---

## 📄 License

MIT License
