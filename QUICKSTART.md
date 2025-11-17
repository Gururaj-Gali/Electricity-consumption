# Quick Start Guide

## Running the Web Application

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

**Important:** If you see any "ModuleNotFoundError", run this command first!

### Step 2: Start the Web Server

**Windows (Command Prompt):**
```bash
python app.py
```

**Windows (PowerShell):**
```powershell
python app.py
```

**Or use the batch file:**
Double-click `run_server.bat`

### Step 3: Check the Terminal Output

You should see something like:
```
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

**If you see errors, check TROUBLESHOOTING.md**

### Step 4: Open Your Browser
Navigate to: **http://localhost:5000**

**If the page doesn't load:**
- Make sure the server is running (check terminal)
- Try: **http://127.0.0.1:5000**
- Check if port 5000 is already in use

## Using the Web Interface

### 1. Train a Model
- Click on **"Train Model"** in the navigation
- Choose **"Use Sample Data"** (or upload your own CSV file)
- Select model type: **Random Forest** (recommended) or **Linear Regression**
- Click **"Train Model"**
- Wait for training to complete and view results

### 2. Make Predictions
- Click on **"Predict"** in the navigation
- Choose prediction type:
  - **Single Prediction**: Enter temperature and humidity values
  - **Batch Prediction**: Predict for multiple days
- Click **"Predict"** to see results

## Sample Data Format

If you want to upload your own data, your CSV should look like this:

```csv
date,temperature,humidity,electricity_consumption
2023-01-01,20.5,65.0,120.5
2023-01-02,22.3,60.0,115.2
2023-01-03,25.1,55.0,130.8
```

**Required columns:**
- `temperature` (in Celsius)
- `humidity` (percentage)
- `electricity_consumption` (in kWh)

**Optional columns:**
- `date` or `timestamp` (for time-based features)

## Troubleshooting

**Port already in use?**
- Change the port in `app.py`: `app.run(debug=True, port=5001)`

**Model not found error?**
- Make sure you've trained a model first using the "Train Model" page

**Import errors?**
- Make sure all dependencies are installed: `pip install -r requirements.txt`

## API Usage

You can also use the API programmatically:

```python
import requests

response = requests.post('http://localhost:5000/api/predict', 
    json={'temperature': 25.5, 'humidity': 65.0})
print(response.json())
```

Output:
```json
{
  "temperature": 25.5,
  "humidity": 65.0,
  "predicted_consumption": 125.34
}
```

