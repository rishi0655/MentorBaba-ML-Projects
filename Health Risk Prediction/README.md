# 🏥 Health Risk Prediction - BMI Prediction Model

A simple regression model to predict BMI based on lifestyle features using PyTorch.

## 🎯 Objective
Build a regression model to predict BMI using lifestyle factors like sleep hours, daily steps, and calorie intake.

## 📊 Dataset
- **Size**: 15 samples
- **Features**: Sleep Hours, Daily Steps, Calories Intake
- **Target**: BMI values
- **Type**: Dummy dataset for demonstration

## 🛠️ Implementation

### Step 1: Dataset Generation
Created synthetic data with realistic lifestyle patterns and corresponding BMI values.

### Step 2: Data Normalization
Applied StandardScaler to normalize features for better model performance.

### Step 3: Model Training
- **Architecture**: Simple Linear Regression (3 inputs → 1 output)
- **Framework**: PyTorch
- **Optimizer**: Adam
- **Loss Function**: Mean Squared Error (MSE)
- **Epochs**: 1000

### Step 4: Evaluation
- **MSE**: Mean Squared Error
- **R² Score**: Coefficient of determination
- **Visualizations**: Training loss, actual vs predicted plots

### Step 5: Predictions
Test predictions on new lifestyle data samples.

## 🚀 How to Run

### Option 1: Google Colab
1. Upload `health_risk_prediction.ipynb` to Google Colab
2. Run all cells

### Option 2: Local Setup
```bash
pip install -r requirements.txt
jupyter notebook health_risk_prediction.ipynb
```

### Option 3: Python Script
```bash
python bmi_prediction.py
```

## 📈 Results
- **Model Type**: PyTorch Linear Regression
- **Performance**: Good R² score indicating model learns lifestyle-BMI relationships
- **Key Insights**: 
  - Higher calorie intake correlates with higher BMI
  - Better sleep and more steps correlate with healthier BMI ranges

## 📁 Files
- `health_risk_prediction.ipynb` - Complete Jupyter notebook
- `bmi_prediction.py` - Simple Python script
- `requirements.txt` - Dependencies
- `README.md` - Documentation

---
**Project**: MentorBaba Internship Assignment  
**Author**: Rishi  
**Date**: August 2025