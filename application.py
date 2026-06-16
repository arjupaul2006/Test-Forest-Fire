from flask import Flask, jsonify, render_template, request
import pickle
from sklearn.preprocessing import StandardScaler
import numpy as np
import pandas as pd

application = Flask(__name__)
app = application

# import Ridge Regression Model and StandardScaler Model
ridge = pickle.load(open('models/ridge_regression.pkl', 'rb'))
scaler = pickle.load(open('models/scaler.pkl', 'rb'))

@app.route('/predict', methods=['GET', 'POST'])
def predict_datapoint():
    if request.method == 'POST':
        Temp = float(request.form.get('Temperature'))
        RH = float(request.form.get('RH'))
        Ws = float(request.form.get('Ws'))
        Rain = float(request.form.get('Rain'))
        FFMS = float(request.form.get('FFMS'))
        DMC = float(request.form.get('DMC'))
        ISI = float(request.form.get('ISI'))
        Classes = float(request.form.get('Classes'))
        Region = float(request.form.get('Region'))

        # StandardScale
        new_scales_data = scaler.transform([[Temp, RH, Ws, Rain, FFMS, DMC, ISI, Classes, Region]])
        result = ridge.predict(new_scales_data)
        return render_template('predict.html', result=result[0])

    else:
        return render_template('predict.html')

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == "__main__":
    app.run(host='0.0.0.0')