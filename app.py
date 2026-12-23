from decimal import Decimal, InvalidOperation

from flask import Flask, request, redirect, render_template

app = Flask(__name__)
expenses = []  # kept in memory, so the list resets when the app restarts


@app.route("/", methods=["GET", "POST"])
def home():
    error = ""
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        try:
            amount = Decimal(request.form.get("amount", "").strip())
        except InvalidOperation:
            amount = None

        if name and amount is not None and amount.is_finite() and 0 < amount <= 10_000_000:
            expenses.append({"name": name, "amount": amount})
            return redirect("/")
        error = "Enter a name and an amount from 0.01 to 10,000,000."

    total = sum((e["amount"] for e in expenses), Decimal("0"))
    return render_template("index.html", expenses=expenses, total=total, error=error)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
