import pandas as pd 
import matplotlib.pyplot as plt

# Load flight price data
data = pd.read_csv("data/flight_prices.csv")

# Calculate price volatility
volatility = data['price'].std()

# Check price trend
trend = data['price'].iloc[-1] - data['price'].iloc[0] // Calculate price trend as the difference between the last(today) and first price

# Make recommendation
if trend > 0 and volatility < 50:
    recommendation = "BOOK NOW"
    reason = "Prices are trending upward and stable"

elif trend < 0 and volatility < 50:
    recommendation = "WAIT"
    reason = "Prices are trending downward and stable"

elif volatility >= 50:
    recommendation = "WAIT"
    reason = "Prices are very volatile; could drop further"

else:
    recommendation = "WAIT"
    reason = "Prices are slightly decreasing"

# Print results
print("Flight Route:", data['route'].iloc[0])
print("Current Price:", data['price'].iloc[-1])
print("Price Volatility:", round(volatility, 2))
print("Price Trend:", "Upward" if trend > 0 else "Downward")
print("Recommendation:", recommendation)
print("Reason:", reason)

#  PLOT GRAPH
plt.figure()

plt.plot(data['price'], marker='o')
plt.title("Flight Price Trend")
plt.xlabel("Time (Days)")
plt.ylabel("Price")

plt.grid()

plt.show()