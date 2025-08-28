# 🎓 MentorBaba ML Internship Projects

This repository contains two machine learning projects completed during the MentorBaba internship program.

## 📁 Project Structure

```
MentorBaba Ml/
├── Health Risk Prediction/          # BMI Prediction using PyTorch
│   ├── health_risk_prediction.ipynb
│   ├── bmi_prediction.py
│   ├── requirements.txt
│   └── README.md
├── Smart Resume Screener/           # Resume-Job Matching using NLP
│   ├── smart_resume_screener.ipynb
│   ├── app.py
│   ├── requirements.txt
│   └── README.md
└── README.md                        # This file
```

## 🚀 Projects Overview

### 1. 🏥 Health Risk Prediction
**Objective**: Predict BMI based on lifestyle features using regression

**Tech Stack**: PyTorch, Scikit-learn, Pandas, Matplotlib

**Key Features**:
- Dataset: 15 samples with Sleep Hours, Daily Steps, Calories Intake
- Model: PyTorch Linear Regression
- Evaluation: MSE, R² Score
- Visualizations: Training loss, actual vs predicted plots

**How to Run**:
```bash
cd "Health Risk Prediction"
pip install -r requirements.txt
jupyter notebook health_risk_prediction.ipynb
```

### 2. 🎯 Smart Resume Screener
**Objective**: Predict resume-job description matching using NLP

**Tech Stack**: Scikit-learn, TF-IDF, Streamlit, NLTK

**Key Features**:
- Dataset: 15 JD-Resume pairs with balanced labels
- Models: Logistic Regression, Random Forest
- Dashboard: Interactive Streamlit web app
- Analysis: Feature importance, confusion matrix

**How to Run**:
```bash
cd "Smart Resume Screener"
pip install -r requirements.txt
streamlit run app.py
```

## 🎯 Learning Outcomes

### Technical Skills Developed:
- **Machine Learning**: Regression, Classification, Model Evaluation
- **Deep Learning**: PyTorch, Neural Networks
- **NLP**: Text Preprocessing, TF-IDF, Feature Extraction
- **Data Science**: Pandas, NumPy, Visualization
- **Web Development**: Streamlit Dashboard Creation
- **Project Management**: End-to-end ML Pipeline

### Real-world Applications:
- **Healthcare**: BMI prediction for health risk assessment
- **HR Technology**: Automated resume screening systems
- **Data Analysis**: Feature importance and model interpretation
- **Web Applications**: Interactive ML dashboards

## 🛠️ Technologies Used

| Category | Technologies |
|----------|-------------|
| **ML Frameworks** | PyTorch, Scikit-learn |
| **Data Processing** | Pandas, NumPy |
| **Visualization** | Matplotlib, Seaborn |
| **NLP** | NLTK, TF-IDF |
| **Web Framework** | Streamlit |
| **Development** | Jupyter Notebooks, Python |

## 📊 Results Summary

### Health Risk Prediction:
- **Model**: PyTorch Linear Regression
- **Performance**: Good R² score, low MSE
- **Insights**: Lifestyle factors correlate with BMI

### Smart Resume Screener:
- **Best Model**: Logistic Regression (85%+ accuracy)
- **Key Features**: Technical skills, programming languages
- **Dashboard**: Real-time resume screening capability

## 🚀 Future Enhancements

### Health Risk Prediction:
- Larger dataset with more health indicators
- Advanced neural network architectures
- Real-time health monitoring integration

### Smart Resume Screener:
- BERT embeddings for better text understanding
- Multi-class job category classification
- Database integration for resume storage

## 🏆 MentorBaba Impact

These projects demonstrate:
- **Practical AI Applications** in healthcare and HR
- **End-to-end ML Pipeline** development
- **Interactive Dashboard** creation
- **Professional Documentation** and code organization
- **Real-world Problem Solving** using machine learning

## 📝 How to Use This Repository

1. **Clone the repository**
2. **Navigate to desired project folder**
3. **Install dependencies** using `pip install -r requirements.txt`
4. **Run Jupyter notebooks** or **Streamlit apps**
5. **Explore the code** and experiment with different parameters

## 🤝 Contributing

This repository is part of the MentorBaba internship program. For questions or suggestions, please reach out through the program channels.

---

**Created by**: Rishi  
**Program**: MentorBaba ML Internship  
**Date**: August 2025  
**Status**: ✅ Complete and Ready for GitHub

**Repository**: Ready for professional showcase and GitHub upload