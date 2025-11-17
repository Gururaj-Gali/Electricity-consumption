# Troubleshooting Guide

## The Website is Not Running

### Step 1: Check if Dependencies are Installed

Run this command to install all required packages:
```bash
pip install -r requirements.txt
```

### Step 2: Start the Server

**Option A: Using Python directly**
```bash
python app.py
```

**Option B: Using the batch file (Windows)**
Double-click `run_server.bat` or run:
```bash
run_server.bat
```

**Option C: Using PowerShell script**
```powershell
.\run_server.ps1
```

### Step 3: Check the Output

When you run `python app.py`, you should see output like:
```
Generating sample data...
 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment.
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

### Step 4: Open Your Browser

Once you see the "Running on" message, open your web browser and go to:
```
http://localhost:5000
```
or
```
http://127.0.0.1:5000
```

## Common Issues and Solutions

### Issue 1: "ModuleNotFoundError"
**Solution:** Install dependencies:
```bash
pip install -r requirements.txt
```

### Issue 2: "Port 5000 is already in use"
**Solution:** Change the port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to 5001
```
Then access: `http://localhost:5001`

### Issue 3: "Address already in use"
**Solution:** 
1. Close any other Flask applications running
2. Or use a different port (see Issue 2)

### Issue 4: Browser shows "This site can't be reached"
**Solutions:**
- Make sure the server is actually running (check terminal output)
- Try `http://127.0.0.1:5000` instead of `localhost:5000`
- Check Windows Firewall settings
- Make sure you're using the correct port number

### Issue 5: "Model not found" error when predicting
**Solution:** You need to train a model first:
1. Go to "Train Model" page
2. Select "Use Sample Data" or upload your CSV
3. Click "Train Model"
4. Wait for training to complete
5. Then you can make predictions

### Issue 6: Template not found error
**Solution:** Make sure the `templates` folder exists and contains all HTML files:
- base.html
- index.html
- train.html
- train_result.html
- predict.html
- predict_result.html
- error.html

### Issue 7: Static files (CSS/JS) not loading
**Solution:** Make sure the `static` folder structure is correct:
```
static/
  css/
    style.css
  js/
    main.js
```

## Testing the Application

Run the test script to verify everything works:
```bash
python test_server.py
```

This will test:
- App imports correctly
- All routes are accessible
- No syntax errors

## Getting Help

If you're still having issues:

1. **Check the terminal output** - Error messages will appear there
2. **Run the test script** - `python test_server.py`
3. **Check Python version** - Should be Python 3.8 or higher:
   ```bash
   python --version
   ```
4. **Verify file structure** - Make sure all files are in the correct locations

## Quick Start Checklist

- [ ] All dependencies installed (`pip install -r requirements.txt`)
- [ ] Server started (`python app.py`)
- [ ] Browser opened to `http://localhost:5000`
- [ ] No error messages in terminal
- [ ] Home page loads correctly

## Still Not Working?

1. Copy the exact error message from the terminal
2. Check which step you're on from the checklist above
3. Verify your Python version: `python --version` (should be 3.8+)
4. Make sure you're in the correct directory (the one containing `app.py`)

