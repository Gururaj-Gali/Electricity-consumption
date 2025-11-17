"""
Flask web application for electricity consumption prediction.
"""

from flask import Flask, render_template, request, jsonify, send_file, session
import os
import json
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import base64
import io
from matplotlib.figure import Figure
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend

from data_processor import DataProcessor
from model_trainer import ModelTrainer
from predictor import ElectricityPredictor
from generate_sample_data import generate_sample_data

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create necessary directories
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs('static/plots', exist_ok=True)
os.makedirs('templates', exist_ok=True)
os.makedirs('static/css', exist_ok=True)
os.makedirs('static/js', exist_ok=True)


@app.route('/')
def index():
    """Home page."""
    return render_template('index.html')


@app.route('/train', methods=['GET', 'POST'])
def train():
    """Train model page."""
    if request.method == 'POST':
        try:
            # Get form data
            model_type = request.form.get('model_type', 'random_forest')
            use_sample_data = request.form.get('use_sample_data') == 'on'
            
            # Handle file upload or use sample data
            if use_sample_data or 'file' not in request.files or request.files['file'].filename == '':
                # Generate sample data
                data_file = 'electricity_data.csv'
                if not os.path.exists(data_file):
                    generate_sample_data(n_samples=1000, output_file=data_file)
                message = "Using sample data"
            else:
                file = request.files['file']
                data_file = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
                file.save(data_file)
                message = f"Using uploaded file: {file.filename}"
            
            # Process and train
            processor = DataProcessor()
            df = processor.load_data(data_file)
            df_clean = processor.clean_data(df)
            df_features = processor.create_features(df_clean)
            X, y = processor.prepare_data(df_features)
            X_train, X_test, y_train, y_test = processor.split_data(X, y)
            
            # Train model
            trainer = ModelTrainer(model_type=model_type)
            trainer.train(X_train, y_train)
            
            # Evaluate
            metrics = trainer.evaluate(X_test, y_test)
            
            # Save model
            model_path = 'electricity_model.pkl'
            trainer.save_model(model_path)
            
            # Get feature importance if available
            feature_importance = None
            if model_type == 'random_forest':
                importance_df = trainer.get_feature_importance()
                if importance_df is not None:
                    feature_importance = importance_df.to_dict('records')
            
            # Create visualizations
            plot_urls = create_visualizations(df_clean, X_test, y_test, trainer)
            
            # Store in session
            session['model_trained'] = True
            session['metrics'] = metrics
            session['model_type'] = model_type
            
            return render_template('train_result.html', 
                                 metrics=metrics,
                                 feature_importance=feature_importance,
                                 plot_urls=plot_urls,
                                 message=message,
                                 model_type=model_type)
        
        except Exception as e:
            return render_template('error.html', error=str(e))
    
    return render_template('train.html')


@app.route('/predict', methods=['GET', 'POST'])
def predict():
    """Prediction page."""
    if request.method == 'POST':
        try:
            # Check if model exists
            model_path = 'electricity_model.pkl'
            if not os.path.exists(model_path):
                return render_template('error.html', 
                                     error="Model not found. Please train a model first.")
            
            # Get prediction type
            prediction_type = request.form.get('prediction_type', 'single')
            
            if prediction_type == 'single':
                # Single prediction
                temperature = float(request.form.get('temperature'))
                humidity = float(request.form.get('humidity'))
                
                predictor = ElectricityPredictor(model_path)
                prediction = predictor.predict_single(temperature, humidity)
                
                return render_template('predict_result.html',
                                     prediction=prediction,
                                     temperature=temperature,
                                     humidity=humidity,
                                     prediction_type='single')
            
            else:
                # Batch prediction
                num_days = int(request.form.get('num_days', 7))
                start_date = request.form.get('start_date', datetime.now().strftime('%Y-%m-%d'))
                
                # Generate future temperatures and humidities (you can modify this)
                # For demo, using sample values
                np.random.seed(42)
                future_temperatures = (20 + 10 * np.sin(np.linspace(0, 2*np.pi, num_days)) + 
                                     np.random.normal(0, 2, num_days)).tolist()
                future_humidities = (60 - 0.5 * (np.array(future_temperatures) - 20) + 
                                   np.random.normal(0, 5, num_days)).tolist()
                
                predictor = ElectricityPredictor(model_path)
                future_predictions = predictor.predict_future(
                    future_temperatures=future_temperatures,
                    future_humidities=future_humidities,
                    start_date=start_date
                )
                
                # Create visualization
                plot_url = create_prediction_plot(future_predictions)
                
                return render_template('predict_result.html',
                                     predictions=future_predictions.to_dict('records'),
                                     prediction_type='batch',
                                     plot_url=plot_url,
                                     num_days=num_days)
        
        except Exception as e:
            return render_template('error.html', error=str(e))
    
    return render_template('predict.html')


@app.route('/api/predict', methods=['POST'])
def api_predict():
    """API endpoint for predictions."""
    try:
        model_path = 'electricity_model.pkl'
        if not os.path.exists(model_path):
            return jsonify({'error': 'Model not found. Please train a model first.'}), 404
        
        data = request.get_json()
        temperature = float(data.get('temperature'))
        humidity = float(data.get('humidity'))
        
        predictor = ElectricityPredictor(model_path)
        prediction = predictor.predict_single(temperature, humidity)
        
        return jsonify({
            'temperature': temperature,
            'humidity': humidity,
            'predicted_consumption': round(prediction, 2)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400


def create_visualizations(df, X_test, y_test, trainer):
    """Create visualization plots and return as base64 encoded images."""
    plot_urls = {}
    
    try:
        # Actual vs Predicted plot
        y_pred = trainer.predict(X_test)
        fig = Figure(figsize=(10, 6))
        ax = fig.add_subplot(111)
        ax.scatter(y_test, y_pred, alpha=0.5)
        ax.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
        ax.set_xlabel('Actual Consumption (kWh)')
        ax.set_ylabel('Predicted Consumption (kWh)')
        ax.set_title('Actual vs Predicted Consumption')
        ax.grid(True, alpha=0.3)
        
        buf = io.BytesIO()
        fig.savefig(buf, format='png', dpi=100, bbox_inches='tight')
        buf.seek(0)
        plot_urls['actual_vs_predicted'] = base64.b64encode(buf.read()).decode('utf-8')
        buf.close()
        
        # Correlation heatmap
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 1:
            corr_matrix = df[numeric_cols].corr()
            fig = Figure(figsize=(10, 8))
            ax = fig.add_subplot(111)
            im = ax.imshow(corr_matrix, cmap='coolwarm', aspect='auto', vmin=-1, vmax=1)
            ax.set_xticks(range(len(corr_matrix.columns)))
            ax.set_yticks(range(len(corr_matrix.columns)))
            ax.set_xticklabels(corr_matrix.columns, rotation=45, ha='right')
            ax.set_yticklabels(corr_matrix.columns)
            fig.colorbar(im, ax=ax)
            ax.set_title('Correlation Matrix')
            
            # Add text annotations
            for i in range(len(corr_matrix.columns)):
                for j in range(len(corr_matrix.columns)):
                    text = ax.text(j, i, f'{corr_matrix.iloc[i, j]:.2f}',
                                 ha="center", va="center", color="black", fontsize=8)
            
            buf = io.BytesIO()
            fig.savefig(buf, format='png', dpi=100, bbox_inches='tight')
            buf.seek(0)
            plot_urls['correlation'] = base64.b64encode(buf.read()).decode('utf-8')
            buf.close()
        
    except Exception as e:
        print(f"Error creating visualizations: {e}")
    
    return plot_urls


def create_prediction_plot(future_predictions):
    """Create a plot for future predictions."""
    try:
        fig = Figure(figsize=(12, 6))
        ax = fig.add_subplot(111)
        
        dates = pd.to_datetime(future_predictions['date']) if 'date' in future_predictions.columns else range(len(future_predictions))
        ax.plot(dates, future_predictions['predicted_consumption'], marker='o', linewidth=2, markersize=8)
        ax.set_xlabel('Date')
        ax.set_ylabel('Predicted Consumption (kWh)')
        ax.set_title('Future Electricity Consumption Predictions')
        ax.grid(True, alpha=0.3)
        
        if 'date' in future_predictions.columns:
            fig.autofmt_xdate()
        
        buf = io.BytesIO()
        fig.savefig(buf, format='png', dpi=100, bbox_inches='tight')
        buf.seek(0)
        plot_url = base64.b64encode(buf.read()).decode('utf-8')
        buf.close()
        
        return plot_url
    except Exception as e:
        print(f"Error creating prediction plot: {e}")
        return None


if __name__ == '__main__':
    # Generate sample data if it doesn't exist
    if not os.path.exists('electricity_data.csv'):
        print("Generating sample data...")
        generate_sample_data(n_samples=1000, output_file='electricity_data.csv')
    
    app.run(debug=True, host='0.0.0.0', port=5000)

