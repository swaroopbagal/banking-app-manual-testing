"""Local-only demo banking app for QA practice. Never use real credentials or data."""
from datetime import datetime
from decimal import Decimal, InvalidOperation
from flask import Flask, request, redirect, url_for, session, render_template_string, flash

app = Flask(__name__)
app.secret_key = "local-qa-demo-change-me"
DEMO_USER = {"username": "testuser", "password": "Password123!"}
ACCOUNTS = {"1002003001": {"name": "Test Customer", "balance": Decimal("25000.00")}}
BENEFICIARIES = []
TRANSACTIONS = []

PAGE = """
<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{{ title }} | QA Demo Bank</title><style>
body{font:16px Arial,sans-serif;background:#f3f6fb;margin:0;color:#182235}.nav{background:#142b4a;color:white;padding:16px 5%;display:flex;gap:22px;align-items:center;flex-wrap:wrap}.nav a{color:white;text-decoration:none}.wrap{max-width:900px;margin:32px auto;padding:0 18px}.card{background:white;padding:24px;border-radius:12px;box-shadow:0 3px 15px #142b4a12;margin:16px 0}input,button{padding:11px;margin:7px 0;max-width:100%;box-sizing:border-box}input{width:320px;border:1px solid #b9c5d5;border-radius:6px}button{background:#1769aa;color:white;border:0;border-radius:6px;cursor:pointer}table{border-collapse:collapse;width:100%}td,th{padding:10px;border-bottom:1px solid #ddd;text-align:left}.msg{padding:10px;background:#fff1c9;border-radius:6px}.muted{color:#667085;font-size:14px}
</style></head><body>
{% if session.get('user') %}<nav class="nav"><b>QA Demo Bank</b><a href="{{ url_for('dashboard') }}">Dashboard</a><a href="{{ url_for('beneficiaries') }}">Beneficiaries</a><a href="{{ url_for('transfer') }}">Transfer</a><a href="{{ url_for('history') }}">History</a><a href="{{ url_for('logout') }}">Logout</a></nav>{% endif %}
<main class="wrap"><h1>{{ title }}</h1>{% for message in get_flashed_messages() %}<p class="msg">{{ message }}</p>{% endfor %}{{ body|safe }}</main></body></html>
"""

def page(title, body):
    return render_template_string(PAGE, title=title, body=body)

@app.get("/")
def index():
    return redirect(url_for("dashboard") if session.get("user") else url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if username == DEMO_USER["username"] and password == DEMO_USER["password"]:
            session.clear()
            session["user"] = username
            return redirect(url_for("dashboard"))
        flash("Invalid username or password.")
    body = """<section class="card"><p>Sign in with the demo credentials.</p><form method="post">
    <label>Username<br><input name="username" required></label><br>
    <label>Password<br><input name="password" type="password" required></label><br>
    <button type="submit">Login</button></form><p class="muted">Demo only: testuser / Password123!</p></section>"""
    return page("Login", body)

@app.get("/logout")
def logout():
    session.clear()
    flash("You have been logged out.")
    return redirect(url_for("login"))

@app.get("/dashboard")
def dashboard():
    if not session.get("user"): return redirect(url_for("login"))
    balance = ACCOUNTS["1002003001"]["balance"]
    body = f"""<section class="card"><h2>Welcome, Test Customer</h2><p>Account: ****3001</p><h2>Available balance: ₹{balance:.2f}</h2><p>Use synthetic data only.</p></section>"""
    return page("Dashboard", body)

@app.route("/beneficiaries", methods=["GET", "POST"])
def beneficiaries():
    if not session.get("user"): return redirect(url_for("login"))
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        account = request.form.get("account", "").strip()
        if not name or not account.isdigit() or len(account) != 10:
            flash("Enter a name and a 10-digit account number.")
        elif any(x["account"] == account for x in BENEFICIARIES):
            flash("This beneficiary already exists.")
        else:
            BENEFICIARIES.append({"name": name, "account": account})
            flash("Beneficiary added.")
    rows = "".join(f"<tr><td>{b['name']}</td><td>******{b['account'][-4:]}</td></tr>" for b in BENEFICIARIES)
    body = f"""<section class="card"><form method="post"><label>Beneficiary name<br><input name="name" required></label><br><label>10-digit account number<br><input name="account" inputmode="numeric" required></label><br><button>Add beneficiary</button></form><h2>Saved beneficiaries</h2><table><tr><th>Name</th><th>Account</th></tr>{rows}</table></section>"""
    return page("Beneficiaries", body)

@app.route("/transfer", methods=["GET", "POST"])
def transfer():
    if not session.get("user"): return redirect(url_for("login"))
    if request.method == "POST":
        account = request.form.get("account", "").strip()
        raw_amount = request.form.get("amount", "").strip()
        try:
            amount = Decimal(raw_amount)
            if not amount.is_finite() or amount <= 0: raise InvalidOperation
            if len(account) != 10 or not account.isdigit(): raise ValueError
            source = ACCOUNTS["1002003001"]
            if amount > source["balance"]:
                flash("Insufficient balance.")
            else:
                source["balance"] -= amount
                TRANSACTIONS.append({"date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "account": account, "amount": amount})
                flash("Transfer completed successfully.")
                return redirect(url_for("history"))
        except (InvalidOperation, ValueError):
            flash("Enter a valid 10-digit account and a positive amount.")
    body = """<section class="card"><form method="post"><label>Beneficiary account number<br><input name="account" inputmode="numeric" required></label><br><label>Amount (INR)<br><input name="amount" type="number" min="0.01" step="0.01" required></label><br><button type="submit">Submit transfer</button></form><p class="muted">Local demo only; data is temporary.</p></section>"""
    return page("Fund Transfer", body)

@app.get("/history")
def history():
    if not session.get("user"): return redirect(url_for("login"))
    rows = "".join(f"<tr><td>{t['date']}</td><td>******{t['account'][-4:]}</td><td>₹{t['amount']:.2f}</td></tr>" for t in TRANSACTIONS)
    body = f"""<section class="card"><table><tr><th>Date</th><th>Beneficiary</th><th>Amount</th></tr>{rows}</table>{'<p>No transactions yet.</p>' if not rows else ''}</section>"""
    return page("Transaction History", body)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
