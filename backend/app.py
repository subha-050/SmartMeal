from flask import Flask, jsonify
import pandas as pd
from sklearn.linear_model import LinearRegression

app = Flask(__name__)

# Load dataset
df = pd.read_csv('../data/meal_data.csv')

# Convert day to numeric
df['day_num'] = df['day'].astype('category').cat.codes

X = df[['day_num']]
y = df['meal_count']

model = LinearRegression()
model.fit(X, y)

@app.route('/predict/<day_num>')
def predict(day_num):
    prediction = model.predict([[int(day_num)]])[0]
    return jsonify({
        "predicted_meals": int(prediction),
        "recommended_quantity_kg": round(prediction * 0.35, 2)
    })

if __name__ == '__main__':
    app.run(debug=True)
