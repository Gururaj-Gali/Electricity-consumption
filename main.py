"""
Main script for electricity consumption prediction project.
Trains a model and makes predictions on future data.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from data_processor import DataProcessor
from model_trainer import ModelTrainer
from predictor import ElectricityPredictor
import os


def visualize_data(df: pd.DataFrame, output_dir: str = 'plots'):
    """Create visualizations of the data."""
    os.makedirs(output_dir, exist_ok=True)
    
    # Set style
    sns.set_style("whitegrid")
    plt.rcParams['figure.figsize'] = (12, 6)
    
    # Correlation heatmap
    plt.figure(figsize=(10, 8))
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    correlation_matrix = df[numeric_cols].corr()
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, fmt='.2f')
    plt.title('Correlation Matrix')
    plt.tight_layout()
    plt.savefig(f'{output_dir}/correlation_matrix.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # Time series plot
    if 'date' in df.columns:
        plt.figure(figsize=(14, 8))
        fig, axes = plt.subplots(3, 1, figsize=(14, 10))
        
        df_sorted = df.sort_values('date')
        
        axes[0].plot(df_sorted['date'], df_sorted['temperature'], color='red', alpha=0.7)
        axes[0].set_title('Temperature Over Time')
        axes[0].set_ylabel('Temperature (°C)')
        axes[0].grid(True, alpha=0.3)
        
        axes[1].plot(df_sorted['date'], df_sorted['humidity'], color='blue', alpha=0.7)
        axes[1].set_title('Humidity Over Time')
        axes[1].set_ylabel('Humidity (%)')
        axes[1].grid(True, alpha=0.3)
        
        axes[2].plot(df_sorted['date'], df_sorted['electricity_consumption'], color='green', alpha=0.7)
        axes[2].set_title('Electricity Consumption Over Time')
        axes[2].set_ylabel('Consumption (kWh)')
        axes[2].set_xlabel('Date')
        axes[2].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(f'{output_dir}/time_series.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    # Scatter plots
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    axes[0].scatter(df['temperature'], df['electricity_consumption'], alpha=0.5)
    axes[0].set_xlabel('Temperature (°C)')
    axes[0].set_ylabel('Electricity Consumption (kWh)')
    axes[0].set_title('Temperature vs Electricity Consumption')
    axes[0].grid(True, alpha=0.3)
    
    axes[1].scatter(df['humidity'], df['electricity_consumption'], alpha=0.5, color='orange')
    axes[1].set_xlabel('Humidity (%)')
    axes[1].set_ylabel('Electricity Consumption (kWh)')
    axes[1].set_title('Humidity vs Electricity Consumption')
    axes[1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(f'{output_dir}/scatter_plots.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"Visualizations saved to {output_dir}/ directory")


def train_and_evaluate(data_file: str = 'electricity_data.csv', 
                      model_type: str = 'random_forest'):
    """Train and evaluate the model."""
    print("=" * 60)
    print("ELECTRICITY CONSUMPTION PREDICTION - MODEL TRAINING")
    print("=" * 60)
    
    # Initialize data processor
    processor = DataProcessor()
    
    # Load and process data
    print("\n1. Loading data...")
    df = processor.load_data(data_file)
    
    print("\n2. Cleaning data...")
    df_clean = processor.clean_data(df)
    
    print("\n3. Creating features...")
    df_features = processor.create_features(df_clean)
    
    print("\n4. Preparing data for training...")
    X, y = processor.prepare_data(df_features)
    
    print("\n5. Splitting data...")
    X_train, X_test, y_train, y_test = processor.split_data(X, y)
    
    # Train model
    print("\n6. Training model...")
    trainer = ModelTrainer(model_type=model_type)
    trainer.train(X_train, y_train)
    
    # Evaluate model
    print("\n7. Evaluating model...")
    metrics = trainer.evaluate(X_test, y_test)
    
    # Feature importance
    if model_type == 'random_forest':
        print("\n8. Feature Importance:")
        importance_df = trainer.get_feature_importance()
        print(importance_df)
    
    # Save model
    print("\n9. Saving model...")
    trainer.save_model('electricity_model.pkl')
    
    # Create visualizations
    print("\n10. Creating visualizations...")
    visualize_data(df_clean)
    
    return trainer, processor


def make_predictions(model_path: str = 'electricity_model.pkl'):
    """Make predictions on future data."""
    print("\n" + "=" * 60)
    print("MAKING FUTURE PREDICTIONS")
    print("=" * 60)
    
    # Initialize predictor
    predictor = ElectricityPredictor(model_path)
    
    # Example: Predict for next 7 days
    print("\nPredicting electricity consumption for the next 7 days...")
    
    # Sample future data (you can replace this with actual forecast data)
    future_temperatures = [25, 27, 26, 28, 29, 27, 26]
    future_humidities = [65, 60, 70, 55, 50, 65, 68]
    
    future_predictions = predictor.predict_future(
        future_temperatures=future_temperatures,
        future_humidities=future_humidities,
        start_date='2024-01-01'
    )
    
    print("\nFuture Predictions:")
    print(future_predictions)
    
    # Save predictions
    future_predictions.to_csv('future_predictions.csv', index=False)
    print("\nPredictions saved to future_predictions.csv")
    
    # Example single prediction
    print("\n" + "-" * 60)
    print("Example: Single Prediction")
    print("-" * 60)
    single_pred = predictor.predict_single(temperature=25.5, humidity=65.0)
    print(f"Temperature: 25.5°C, Humidity: 65%")
    print(f"Predicted Electricity Consumption: {single_pred:.2f} kWh")


def main():
    """Main function to run the complete pipeline."""
    # Check if data file exists, if not generate sample data
    if not os.path.exists('electricity_data.csv'):
        print("Sample data not found. Generating sample data...")
        from generate_sample_data import generate_sample_data
        generate_sample_data(n_samples=1000, output_file='electricity_data.csv')
        print()
    
    # Train and evaluate model
    trainer, processor = train_and_evaluate(
        data_file='electricity_data.csv',
        model_type='random_forest'  # Change to 'linear' for linear regression
    )
    
    # Make predictions
    make_predictions('electricity_model.pkl')
    
    print("\n" + "=" * 60)
    print("PROCESS COMPLETED SUCCESSFULLY!")
    print("=" * 60)


if __name__ == '__main__':
    main()

