from datetime import date
from decimal import Decimal, InvalidOperation

from flask import Flask, request, redirect, render_template

app = Flask(__name__)
expenses = []  # kept in memory, so the list resets when the app restarts


def find_index(value):
    """Return the position of an existing expense, or None."""
    if value.isdecimal() and int(value) < len(expenses):
        return int(value)
    return None


@app.route("/", methods=["GET", "POST"])
def home():
    error = ""
    # ?edit=2 loads expense number 2 into the form
    index = find_index(request.values.get("edit", ""))
    form = expenses[index] if index is not None else {"name": "", "amount": "", "date": date.today()}

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        try:
            amount = Decimal(request.form.get("amount", "").strip())
            when = date.fromisoformat(request.form.get("date", ""))
        except (InvalidOperation, ValueError):
            amount = when = None

        if name and amount is not None and amount.is_finite() and 0 < amount <= 10_000_000:
            expense = {"name": name, "amount": amount, "date": when}
            if index is None:
                expenses.append(expense)
            else:
                expenses[index] = expense
            return redirect("/")
        error = "Enter a name, a date and an amount from 0.01 to 10,000,000."

    total = sum((e["amount"] for e in expenses), Decimal("0"))
    return render_template("index.html", expenses=expenses, total=total,
                           error=error, form=form, index=index)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

    