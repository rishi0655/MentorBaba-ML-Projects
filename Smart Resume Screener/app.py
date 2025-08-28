import streamlit as st
import pandas as pd
import numpy as np
import re
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import matplotlib.pyplot as plt

# Page config
st.set_page_config(
    page_title="Smart Resume Screener",
    page_icon="🎯",
    layout="wide"
)

def preprocess_text(text):
    """Clean and preprocess text data"""
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    text = ' '.join(text.split())
    return text

@st.cache_data
def load_model():
    """Load or train the model"""
    # Sample data for training
    data = {
        'job_description': [
            "Looking for a Python developer with experience in ML and AWS cloud computing",
            "Seeking Java developer with Spring Boot and microservices experience",
            "Data Scientist position requiring Python, SQL, and machine learning skills",
            "Frontend developer needed with React, JavaScript, and CSS expertise",
            "DevOps engineer with Docker, Kubernetes, and CI/CD pipeline experience",
            "Full stack developer with Node.js, MongoDB, and React experience",
            "Mobile app developer with Flutter and Firebase knowledge required",
            "Backend developer position requiring Python Django and PostgreSQL",
            "AI/ML engineer with TensorFlow, PyTorch, and deep learning experience",
            "Web developer with HTML, CSS, JavaScript, and PHP skills needed"
        ],
        'resume': [
            "Experienced Python engineer skilled in ML, cloud computing, and AWS services",
            "Senior Java developer with 5 years Spring Boot and microservices architecture",
            "Data scientist with expertise in Python, SQL, machine learning, and statistics",
            "Frontend specialist with React, JavaScript, HTML, CSS, and responsive design",
            "DevOps professional with Docker, Kubernetes, Jenkins, and automation tools",
            "Full stack engineer proficient in Node.js, MongoDB, React, and API development",
            "Mobile developer with Flutter, Dart, Firebase, and cross-platform experience",
            "Backend engineer with Python Django, REST APIs, and PostgreSQL database",
            "AI researcher with TensorFlow, PyTorch, deep learning, and computer vision",
            "Web developer skilled in HTML, CSS, JavaScript, PHP, and MySQL"
        ],
        'match': [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    }
    
    df = pd.DataFrame(data)
    df['jd_clean'] = df['job_description'].apply(preprocess_text)
    df['resume_clean'] = df['resume'].apply(preprocess_text)
    df['combined_text'] = df['jd_clean'] + ' ' + df['resume_clean']
    
    vectorizer = TfidfVectorizer(max_features=100, stop_words='english')
    X = vectorizer.fit_transform(df['combined_text'])
    y = df['match']
    
    model = LogisticRegression(random_state=42)
    model.fit(X, y)
    
    return model, vectorizer

def predict_match(jd, resume, model, vectorizer):
    """Predict if resume matches job description"""
    jd_clean = preprocess_text(jd)
    resume_clean = preprocess_text(resume)
    combined = jd_clean + ' ' + resume_clean
    
    features = vectorizer.transform([combined])
    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0]
    
    return prediction, probability

# Main app
def main():
    st.title("🎯 Smart Resume Screener")
    st.markdown("**MentorBaba Internship Project** - AI-powered resume matching system")
    
    # Load model
    model, vectorizer = load_model()
    
    # Sidebar
    st.sidebar.header("📋 Instructions")
    st.sidebar.markdown("""
    1. Enter Job Description
    2. Enter Resume Text
    3. Click 'Screen Resume'
    4. View match results
    """)
    
    # Main interface
    col1, col2 = st.columns(2)
    
    with col1:
        st.header("📄 Job Description")
        jd_text = st.text_area(
            "Enter job description:",
            height=200,
            placeholder="Looking for a Python developer with ML experience..."
        )
    
    with col2:
        st.header("📝 Resume")
        resume_text = st.text_area(
            "Enter resume text:",
            height=200,
            placeholder="Experienced Python engineer with ML skills..."
        )
    
    # Prediction
    if st.button("🔍 Screen Resume", type="primary"):
        if jd_text and resume_text:
            prediction, probability = predict_match(jd_text, resume_text, model, vectorizer)
            
            # Results
            st.header("📊 Screening Results")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                if prediction == 1:
                    st.success("✅ MATCH")
                else:
                    st.error("❌ NO MATCH")
            
            with col2:
                st.metric("Match Probability", f"{probability[1]:.1%}")
            
            with col3:
                st.metric("Confidence", f"{max(probability):.1%}")
            
            # Probability chart
            fig, ax = plt.subplots(figsize=(8, 4))
            labels = ['No Match', 'Match']
            colors = ['#ff6b6b', '#51cf66']
            ax.bar(labels, probability, color=colors, alpha=0.7)
            ax.set_ylabel('Probability')
            ax.set_title('Match Probability Distribution')
            ax.set_ylim(0, 1)
            
            for i, v in enumerate(probability):
                ax.text(i, v + 0.02, f'{v:.1%}', ha='center', va='bottom')
            
            st.pyplot(fig)
            
        else:
            st.warning("Please enter both job description and resume text!")
    
    # Sample data
    st.header("🧪 Try Sample Data")
    
    samples = {
        "Python ML Engineer": {
            "jd": "Looking for a Python developer with machine learning and AWS experience",
            "resume": "Experienced Python engineer with ML, TensorFlow, and cloud computing skills"
        },
        "Frontend Developer": {
            "jd": "Frontend developer needed with React and JavaScript expertise",
            "resume": "Frontend specialist with React, JavaScript, HTML, CSS experience"
        },
        "Mismatch Example": {
            "jd": "Data scientist position requiring Python and ML skills",
            "resume": "Marketing manager with social media and content creation experience"
        }
    }
    
    sample_choice = st.selectbox("Choose sample:", list(samples.keys()))
    
    if st.button("Load Sample"):
        st.rerun()

if __name__ == "__main__":
    main()