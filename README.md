> # Forest Fire FWI Prediction

This is a simple Flask + Machine Learning project.
It predicts **FWI (Fire Weather Index)** using a trained **Ridge Regression** model.

## Files

- `application.py` - Flask app
- `models/ridge_regression.pkl` - trained model
- `models/scaler.pkl` - scaler for input features
- `templates/` - HTML pages
- `notebooks/` - training notebooks and dataset files

## Features Used for Prediction

- Temperature
- RH
- Ws
- Rain
- FFMS
- DMC
- ISI
- Classes
- Region

## Run the Project

1. Create virtual environment:

```bash
python -m venv .venv
```

2. Activate environment (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

3. Install packages:

```bash
pip install flask numpy pandas scikit-learn
```

4. Start app:

```bash
python application.py
```

5. Open in browser:

- Home: `http://127.0.0.1:5000/`
- Predict: `http://127.0.0.1:5000/predict`

## Note

Keep these model files in the `models/` folder:

- `ridge_regression.pkl`
- `scaler.pkl`
