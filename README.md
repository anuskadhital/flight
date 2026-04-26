# Flight Price Predictor

## Overview

This is a full-stack web application that analyzes historical flight price data and provides a recommendation on whether to **book now** or **wait**.

The system uses a Python Flask backend to process data and a frontend built with HTML, CSS, and JavaScript to display results dynamically.

---

##  Features

* Analyze flight price trends 
* Calculate price volatility 
* Provide booking recommendation (BOOK NOW / WAIT)
* Dynamic frontend connected to backend API
* Real-time interaction using JavaScript fetch

---

## How It Works

1. User selects a flight route in the frontend
2. JavaScript sends a request to the backend API
3. Flask backend processes flight data from CSV
4. Calculates:

   * Trend (price increase/decrease)
   * Volatility (price stability)
5. Backend returns result as JSON
6. Frontend displays recommendation


## Project Structure

```
flight/
│
├── backend/
│   └── app.py          # Flask API
│
├── frontend/
│   ├── index.html      # UI
│   ├── style.css       # Styling
│   └── script.js       # API calls
│
├── data/
│   └── flight_prices.csv  # Dataset
│
└── README.md
```


##  API Endpoint

```
GET /api/recommendation?route=AUS-KTM
```

### Example Response:

```json
{
  "route": "AUS-KTM",
  "current_price": 1180,
  "volatility": 14.14,
  "trend": -20,
  "recommendation": "WAIT",
  "reason": "Prices are dropping"
}
```

---

##  Technologies Used

* Python (Flask)
* Pandas (data processing)
* HTML, CSS (frontend UI)
* JavaScript (Fetch API)
* JSON (data communication)

---

##  How to Run the Project

### 1. Start Backend

```bash
cd backend
python3 app.py
```

Backend runs on:

```
http://127.0.0.1:5001
```

---

### 2. Open Frontend

Open `frontend/index.html` in your browser
(or use VS Code Live Server)

---

##  Example Usage

1. Select route (e.g., AUS-KTM)
2. Click **Get Recommendation**
3. View result instantly on screen

---

##  Data Source

Currently uses a **static CSV dataset** for simulation.

> Note: In real-world applications, this would be replaced with live flight APIs such as Amadeus or Skyscanner.

---

##  Learning Outcomes

* Built a full-stack application
* Designed and implemented REST API using Flask
* Connected frontend and backend using Fetch API
* Worked with JSON data exchange
* Implemented basic data analysis using Pandas

---

##  Future Improvements

* Add multiple routes and destinations
* Integrate real-time flight APIs
* Add date-based filtering
* Improve UI (modern design)
* Add graphs and visualizations

---

