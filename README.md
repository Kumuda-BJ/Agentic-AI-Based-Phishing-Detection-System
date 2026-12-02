# Agentic AI-Based Phishing Detection System

## Project Overview

The **Agentic AI-Based Phishing Detection System** is a cybersecurity application developed to identify and analyze potentially malicious phishing URLs.

The system combines a **Random Forest machine learning model** trained using the LegitPhish dataset with rule-based detection techniques to analyze URLs and identify potential phishing threats.

Developed using Python and Streamlit, the application provides an interactive interface where users can submit URLs and receive detection results.

## Key Features

- **URL Analysis:** Accepts user-provided URLs for security analysis.
- **Machine Learning-Based Detection:** Uses a Random Forest classifier to identify phishing and legitimate URLs.
- **Rule-Based Detection:** Applies predefined security rules to identify suspicious URL patterns and characteristics.
- **Combined Detection Approach:** Uses machine learning predictions alongside rule-based checks for threat assessment.
- **Interactive Dashboard:** Provides a user-friendly interface developed using Streamlit.
- **Automated Threat Identification:** Helps users recognize potentially malicious URLs.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Random Forest | Machine learning classification algorithm |
| LegitPhish Dataset | Dataset for phishing detection |
| Rule-Based Detection | Identifying suspicious URL patterns |

## Machine Learning Approach

The system uses the Random Forest algorithm, an ensemble learning technique, for phishing URL classification.

The model is trained using data from the LegitPhish dataset to distinguish between phishing and legitimate URLs.

Alongside the ML model, rule-based detection techniques examine suspicious URL characteristics to support the overall threat analysis.

## System Workflow

1. User enters a URL into the Streamlit application.
2. The system processes the submitted URL.
3. URL characteristics are analyzed.
4. The Random Forest model performs phishing classification.
5. Rule-based checks examine suspicious URL patterns.
6. The system presents the analysis results through the dashboard.

## Technologies and Tools

- Python
- Streamlit
- Scikit-learn
- Random Forest Classifier
- LegitPhish Dataset
- Git and GitHub

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Kumuda-BJ/Agentic-AI-Based-Phishing-Detection-System.git
```

### 2. Navigate to the project folder

```bash
cd Agentic-AI-Based-Phishing-Detection-System
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

## Future Enhancements

- Improve phishing detection performance.
- Expand rule-based security checks.
- Integrate additional threat intelligence sources.
- Enhance automated threat analysis capabilities.

## Author

**Kumuda B J**

GitHub: [Kumuda-BJ](https://github.com/Kumuda-BJ)

---

*Developed as a cybersecurity project exploring machine learning and rule-based approaches to phishing detection.*
