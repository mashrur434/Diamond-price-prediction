from flask import Flask, render_template, request
import pandas as pd
import pickle

app = Flask(__name__)

# Load dataset
data = pd.read_csv('Cleaned_data.csv')

# Load model
with open('RidgeModel .pkl', 'rb') as file:
    model = pickle.load(file)


@app.route('/')
def index():
    cuts = sorted(data['cut'].unique())
    return render_template('index.html', cuts=cuts)

@app.route('/predict', methods=['POST'])
def predict():
    # Collect form inputs
    carat = request.form.get('carat')
    cut= request.form.get('cut')
    depth = request.form.get('depth')
    

    # Check for empty inputs
    if not all([carat, cut, depth]):
        return "Error: One or more fields are empty."

    # Convert numeric fields safely
    try:
        carat = float(carat)
        
        depth= float(depth)
    except ValueError:
        return "Error: Please enter valid numbers for carat, cut, and depth."

    # Create DataFrame
    input_df = pd.DataFrame([[carat,cut,depth]],
                            columns=['carat', 'cut', 'depth'])

    # Make prediction
    prediction = model.predict(input_df)[0]

    # Return the result
    return f" Diamond Price: {round(prediction, 2)}"

if __name__ == "__main__":
    app.run(debug=True, port=5004)
