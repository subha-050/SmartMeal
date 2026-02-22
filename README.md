# 🍽️ SmartMeal — AI-Based Food Demand Forecasting System

SmartMeal is an AI/ML project designed to **reduce food wastage in institutions** like hostels, colleges, and NGOs by predicting meal demand using historical data.

## 🌍 Social Impact
Food waste is a major global issue. SmartMeal helps kitchens:
- Predict how many people will eat
- Cook the right quantity
- Reduce waste and cost
- Promote sustainable consumption

## 🧠 How It Works
We use **time-series inspired regression modeling**:
1. Collect historical attendance data
2. Engineer time-based features (weekday, trends)
3. Train ML model to forecast demand
4. Provide recommended cooking quantity

## 🏗️ Project Structure
```
SmartMeal_Project/
 ├── backend/          # Flask API + ML model
 ├── frontend/         # Simple UI
 ├── data/             # Sample dataset
 ├── requirements.txt
 └── README.md
```

## ⚙️ Tech Stack
- Python
- Pandas, Scikit-learn
- Flask (Backend API)
- HTML/CSS (Frontend)

## ▶️ How to Run

### 1️⃣ Install dependencies
```
pip install -r requirements.txt
```

### 2️⃣ Run Backend
```
cd backend
python app.py
```

### 3️⃣ Open Frontend
Open:
```
frontend/index.html
```

## 📊 Output
The system predicts:
✔ Expected number of diners  
✔ Suggested meal quantity  

## 🚀 Future Scope
- Real-time IoT attendance integration
- Mobile app dashboard
- Deep learning forecasting (LSTM)
- Multi-location deployment

---
✨ Built to show how AI can solve real societal challenges.
