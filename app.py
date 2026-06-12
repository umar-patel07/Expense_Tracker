from flask import Flask, render_template, request, redirect, url_for, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, date
import calendar

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///expenses.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = 'expense-tracker-secret-key'

db = SQLAlchemy(app)

# ── Models ────────────────────────────────────────────────────────────────────

class Transaction(db.Model):
    id          = db.Column(db.Integer, primary_key=True)
    title       = db.Column(db.String(100), nullable=False)
    amount      = db.Column(db.Float, nullable=False)
    type        = db.Column(db.String(10), nullable=False)   # 'income' or 'expense'
    category    = db.Column(db.String(50), nullable=False)
    date        = db.Column(db.Date, nullable=False, default=date.today)
    note        = db.Column(db.String(200), default='')
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id':       self.id,
            'title':    self.title,
            'amount':   self.amount,
            'type':     self.type,
            'category': self.category,
            'date':     self.date.strftime('%Y-%m-%d'),
            'note':     self.note,
        }

EXPENSE_CATEGORIES = [
    'Food & Dining', 'Transport', 'Shopping', 'Entertainment',
    'Healthcare', 'Education', 'Utilities', 'Rent', 'Other'
]

INCOME_CATEGORIES = [
    'Salary', 'Freelance', 'Business', 'Investment', 'Gift', 'Other'
]

# ── Routes ────────────────────────────────────────────────────────────────────

@app.route('/')
def dashboard():
    today = date.today()
    month = request.args.get('month', today.strftime('%Y-%m'))
    year_str, month_str = month.split('-')
    year, mon = int(year_str), int(month_str)

    transactions = Transaction.query.filter(
        db.extract('year', Transaction.date) == year,
        db.extract('month', Transaction.date) == mon
    ).order_by(Transaction.date.desc()).all()

    total_income  = sum(t.amount for t in transactions if t.type == 'income')
    total_expense = sum(t.amount for t in transactions if t.type == 'expense')
    balance       = total_income - total_expense

    # Build months list for the dropdown (last 12 months)
    months = []
    for i in range(11, -1, -1):
        m = today.month - i
        y = today.year
        while m <= 0:
            m += 12
            y -= 1
        months.append({'value': f'{y}-{m:02d}', 'label': f'{calendar.month_abbr[m]} {y}'})

    return render_template('dashboard.html',
        transactions=transactions,
        total_income=total_income,
        total_expense=total_expense,
        balance=balance,
        selected_month=month,
        months=months,
        expense_categories=EXPENSE_CATEGORIES,
        income_categories=INCOME_CATEGORIES,
        month_name=f"{calendar.month_name[mon]} {year}"
    )

@app.route('/add', methods=['POST'])
def add_transaction():
    title    = request.form.get('title', '').strip()
    amount   = float(request.form.get('amount', 0))
    t_type   = request.form.get('type')
    category = request.form.get('category')
    t_date   = datetime.strptime(request.form.get('date'), '%Y-%m-%d').date()
    note     = request.form.get('note', '').strip()

    txn = Transaction(title=title, amount=amount, type=t_type,
                      category=category, date=t_date, note=note)
    db.session.add(txn)
    db.session.commit()

    month = t_date.strftime('%Y-%m')
    return redirect(url_for('dashboard', month=month))

@app.route('/delete/<int:txn_id>', methods=['POST'])
def delete_transaction(txn_id):
    txn = Transaction.query.get_or_404(txn_id)
    month = txn.date.strftime('%Y-%m')
    db.session.delete(txn)
    db.session.commit()
    return redirect(url_for('dashboard', month=month))

# ── Analytics API ─────────────────────────────────────────────────────────────

@app.route('/api/analytics')
def analytics():
    month = request.args.get('month', date.today().strftime('%Y-%m'))
    year, mon = map(int, month.split('-'))

    transactions = Transaction.query.filter(
        db.extract('year', Transaction.date) == year,
        db.extract('month', Transaction.date) == mon
    ).all()

    # Expense by category (pie chart)
    cat_totals = {}
    for t in transactions:
        if t.type == 'expense':
            cat_totals[t.category] = cat_totals.get(t.category, 0) + t.amount

    # Daily trend (line chart) — sum per day
    days_in_month = calendar.monthrange(year, mon)[1]
    daily_income  = [0] * days_in_month
    daily_expense = [0] * days_in_month
    for t in transactions:
        idx = t.date.day - 1
        if t.type == 'income':
            daily_income[idx] += t.amount
        else:
            daily_expense[idx] += t.amount

    # Last 6 months bar chart
    bar_months, bar_income, bar_expense = [], [], []
    for i in range(5, -1, -1):
        m = mon - i
        y = year
        while m <= 0:
            m += 12
            y -= 1
        txns = Transaction.query.filter(
            db.extract('year', Transaction.date) == y,
            db.extract('month', Transaction.date) == m
        ).all()
        bar_months.append(calendar.month_abbr[m])
        bar_income.append(sum(t.amount for t in txns if t.type == 'income'))
        bar_expense.append(sum(t.amount for t in txns if t.type == 'expense'))

    return jsonify({
        'pie': {
            'labels': list(cat_totals.keys()),
            'data':   list(cat_totals.values()),
        },
        'line': {
            'labels':   list(range(1, days_in_month + 1)),
            'income':   daily_income,
            'expense':  daily_expense,
        },
        'bar': {
            'labels':  bar_months,
            'income':  bar_income,
            'expense': bar_expense,
        }
    })

# ── Init ──────────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        print("✅ Database ready")
    app.run(debug=True)
