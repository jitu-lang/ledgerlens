from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json

    total_sales = sum(d["sales"] for d in data)
    total_expenses = sum(d["expenses"] for d in data)

    insights = []

    if total_expenses > total_sales:
        insights.append("⚠️ Overall expenses exceed sales — high financial risk.")

    for d in data:
        if d["expenses"] > d["sales"]:
            insights.append(f"🚨 {d['month']}: Expenses exceed sales")

    if not insights:
        insights.append("✅ Financials look stable.")

    return jsonify({"insights": insights})

if __name__ == "__main__":
    app.run(debug=True)