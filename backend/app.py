from flask import Flask, jsonify, request
from flask_cors import CORS
import pandas as pd

app = Flask(__name__)
CORS(app)

# Load dataset (make sure path is correct)
data = pd.read_csv("../data/flight_prices.csv")


@app.route("/api/recommendation", methods=["GET"])
def recommendation():

    # Get route from frontend
    route = request.args.get("route", "AUS-KTM")

    # Filter data for selected route
    filtered = data[data["route"] == route]

    # If route not found
    if filtered.empty:
        return jsonify({"error": "Route not found"}), 404

    # Calculations
    volatility = filtered['price'].std()
    trend = filtered['price'].iloc[-1] - filtered['price'].iloc[0]

    # Decision logic
    if trend > 0 and volatility < 50:
        result = "BOOK NOW"
        reason = "Prices are rising and stable"

    elif trend < 0 and volatility < 50:
        result = "WAIT"
        reason = "Prices are dropping"

    elif volatility >= 50:
        result = "WAIT"
        reason = "Too volatile"

    else:
        result = "WAIT"
        reason = "Slight decrease"

    return jsonify({
        "route": route,
        "current_price": int(filtered['price'].iloc[-1]),
        "volatility": float(volatility),
        "trend": float(trend),
        "recommendation": result,
        "reason": reason
    })


if __name__ == "__main__":
    app.run(debug=True, port=5001)