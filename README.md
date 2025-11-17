# Electricity Consumption Prediction Project

This project predicts future electricity consumption based on humidity and temperature using historical data. It uses machine learning techniques to learn patterns from past data and forecast future consumption.

## Features

- **Web Interface**: Beautiful, modern web application built with Flask
- **Data Processing**: Load, clean, and preprocess electricity consumption data
- **Feature Engineering**: Create additional features from temperature and humidity data
- **Model Training**: Train Random Forest or Linear Regression models
- **Future Predictions**: Predict electricity consumption for future dates
- **Visualizations**: Generate plots and analysis charts
- **Model Evaluation**: Comprehensive metrics (RMSE, MAE, R² Score)
- **REST API**: API endpoint for programmatic predictions

## Project Structure

```
.
├── app.py                       # Flask web application
├── main.py                      # Main script to run the complete pipeline
├── data_processor.py            # Data loading and preprocessing
├── model_trainer.py             # Model training and evaluation
├── predictor.py                 # Future prediction module
├── generate_sample_data.py     # Generate synthetic sample data
├── requirements.txt             # Python dependencies
├── README.md                    # This file
├── templates/                   # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── train.html
│   ├── train_result.html
│   ├── predict.html
│   ├── predict_result.html
│   └── error.html
├── static/                      # Static files
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
├── uploads/                     # Uploaded data files
├── electricity_data.csv         # Input data (generated if not present)
├── electricity_model.pkl        # Trained model (generated after training)
└── future_predictions.csv       # Future predictions (generated after prediction)
```

## Installation

1. **Clone or download this project**

2. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Web Application (Recommended)

1. **Start the Flask web server:**
   ```bash
   python app.py
   ```

2. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

3. **Use the web interface to:**
   - Train models with your data or sample data
   - View training results and metrics
   - Make single or batch predictions
   - View visualizations and charts

### Command Line Interface

Run the main script to train the model and make predictions:

```bash
python main.py
```

This will:
1. Generate sample data if `electricity_data.csv` doesn't exist
2. Load and preprocess the data
3. Train a Random Forest model
4. Evaluate the model performance
5. Make predictions for future dates
6. Generate visualizations

### Using Your Own Data

1. **Prepare your data** in CSV format with the following columns:
   - `date` or `timestamp` (optional, for time-based features)
   - `temperature` (required)
   - `humidity` (required)
   - `electricity_consumption` (required, target variable)

2. **Place your data file** as `electricity_data.csv` in the project directory

3. **Run the main script:**
   ```bash
   python main.py
   ```

### Making Custom Predictions

You can use the predictor module directly:

```python
from predictor import ElectricityPredictor

# Load trained model
predictor = ElectricityPredictor('electricity_model.pkl')

# Single prediction
consumption = predictor.predict_single(
    temperature=25.5,
    humidity=65.0
)
print(f"Predicted consumption: {consumption:.2f} kWh")

# Batch predictions
import pandas as pd
future_data = pd.DataFrame({
    'temperature': [25, 27, 26],
    'humidity': [65, 60, 70]
})
predictions = predictor.predict_batch(future_data)
print(predictions)
```

### Training with Different Models

Edit `main.py` and change the model type:

```python
trainer, processor = train_and_evaluate(
    data_file='electricity_data.csv',
    model_type='random_forest'  # or 'linear' for Linear Regression
)
```

## Data Format

Your input CSV file should have the following structure:

| date       | temperature | humidity | electricity_consumption |
|------------|-------------|----------|------------------------|
| 2023-01-01 | 20.5        | 65.0     | 120.5                  |
| 2023-01-02 | 22.3        | 60.0     | 115.2                  |
| ...        | ...         | ...      | ...                    |

## Model Details

### Random Forest Regressor (Default)
- **Advantages**: Handles non-linear relationships, feature importance
- **Parameters**: 
  - n_estimators: 100
  - max_depth: 10
  - min_samples_split: 2

### Linear Regression
- **Advantages**: Fast, interpretable
- **Use case**: When relationships are approximately linear

## Output Files

- **electricity_model.pkl**: Trained model (saved after training)
- **future_predictions.csv**: Future consumption predictions
- **plots/**: Directory containing visualization plots
  - `correlation_matrix.png`: Feature correlations
  - `time_series.png`: Time series plots
  - `scatter_plots.png`: Scatter plots of features vs consumption

## Evaluation Metrics

The model evaluation includes:
- **MSE** (Mean Squared Error): Average squared difference
- **RMSE** (Root Mean Squared Error): Square root of MSE
- **MAE** (Mean Absolute Error): Average absolute difference
- **R² Score**: Coefficient of determination (1.0 = perfect prediction)

## Dependencies

- pandas: Data manipulation
- numpy: Numerical computations
- scikit-learn: Machine learning models
- matplotlib: Plotting
- seaborn: Statistical visualizations
- joblib: Model serialization
- flask: Web framework
- werkzeug: WSGI utilities

## Example Workflow

1. **Generate sample data** (if needed):
   ```python
   from generate_sample_data import generate_sample_data
   generate_sample_data(n_samples=1000, output_file='electricity_data.csv')
   ```

2. **Process and train**:
   ```python
   from data_processor import DataProcessor
   from model_trainer import ModelTrainer
   
   processor = DataProcessor()
   df = processor.load_data('electricity_data.csv')
   df_clean = processor.clean_data(df)
   df_features = processor.create_features(df_clean)
   X, y = processor.prepare_data(df_features)
   X_train, X_test, y_train, y_test = processor.split_data(X, y)
   
   trainer = ModelTrainer(model_type='random_forest')
   trainer.train(X_train, y_train)
   metrics = trainer.evaluate(X_test, y_test)
   trainer.save_model('electricity_model.pkl')
   ```

3. **Make predictions**:
   ```python
   from predictor import ElectricityPredictor
   
   predictor = ElectricityPredictor('electricity_model.pkl')
   future_predictions = predictor.predict_future(
       future_temperatures=[25, 27, 26],
       future_humidities=[65, 60, 70],
       start_date='2024-01-01'
   )
   ```

## Troubleshooting

- **FileNotFoundError**: Make sure `electricity_data.csv` exists or run `generate_sample_data.py` first
- **Missing columns**: Ensure your data has `temperature`, `humidity`, and `electricity_consumption` columns
- **Model not found**: Train the model first by running `main.py`

## API Usage

The web application includes a REST API endpoint for programmatic predictions:

```bash
# Make a prediction via API
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"temperature": 25.5, "humidity": 65.0}'
```

Response:
```json
{
  "temperature": 25.5,
  "humidity": 65.0,
  "predicted_consumption": 125.34
}
```

## Future Enhancements

Potential improvements:
- Support for more advanced models (LSTM, XGBoost)
- Real-time data integration
- User authentication and data persistence
- Export predictions to various formats
- Support for additional features (weather data, time of day, etc.)
- Interactive charts with Chart.js or Plotly

## License

This project is open source and available for educational purposes.

## Contact

For questions or issues, please open an issue in the repository.

#   E l e c t r i c i t y - c o n s u m p t i o n  
 