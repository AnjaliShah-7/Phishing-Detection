<<<<<<< HEAD
=======
# Phishing-Detection
>>>>>>> origin/main
# URL-Based Phishing Website Detection

This project uses Machine Learning to check whether a URL looks legitimate or potentially malicious.

It uses a Random Forest model that studies different features of a URL and predicts whether it is safe-looking or suspicious. A simple web interface is built using Streamlit.

## Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- Random Forest
- Streamlit
- Joblib

## How Does It Work?

The user enters a URL into the application. The system extracts useful information from the URL and passes it to the trained Machine Learning model.

The model then predicts whether the URL is Legitimate or Potentially Malicious.

**Project Flow:**

`URL Input → URL Cleaning → Feature Extraction → ML Model → Prediction`

## Project Files

- `features.py` – Cleans the URL and extracts useful features from it.
- `train.py` – Loads the dataset, trains the model and checks its performance.
- `app.py` – Runs the Streamlit web application.
- `model.joblib` – Stores the trained model.
- `requirements.txt` – Contains the libraries needed to run the project.

## Dataset

Dataset used: [Incertum – Cyber Matrix AI](https://github.com/incertum/cyber-matrix-ai/tree/master/Malicious-URL-Detection-Deep-Learning)

The dataset contains both legitimate and malicious URLs.

**Note:** This project detects potentially malicious URLs in general. It is not limited to phishing websites because the dataset also contains other types of malicious URLs.

## Model Performance

The model was tested on 33,404 URLs.

| Metric | Score |
|---|---:|
| Accuracy | 80.85% |
| Malicious Precision | 79.89% |
| Malicious Recall | 74.12% |
| Malicious F1-score | 76.90% |

### Confusion Matrix

| | Predicted Legitimate | Predicted Malicious |
|---|---:|---:|
| Actual Legitimate | 16,357 | 2,680 |
| Actual Malicious | 3,718 | 10,649 |

The results show that the model can detect many malicious URLs, but it can also make incorrect predictions.

## Important URL Features

The model uses nine features from the URL. Some of the important ones are:

- Number of digits in the URL
- Number of slashes
- Number of hyphens
- Total URL length
- Number of suspicious keywords
- Number of dots
- Presence of an IP address
- Number of subdomains
- Presence of the @ symbol

These features help the model identify patterns commonly found in malicious URLs.

## Application Screenshots

### Main Application
![Main Application](screenshot/A.png)

### Extracted URL Features
![Extracted Features](screenshot/B.png)
## Limitations

- The model checks only the URL text.
- It does not check the actual content of a website.
- It does not check the age of a domain.
- Some legitimate URLs may be marked as malicious.
- Some malicious URLs may be marked as legitimate.
- The confidence score is only the model's estimate and does not guarantee a correct result.

## Future Improvements

- Add more URL and domain-related features.
- Compare Random Forest with other Machine Learning models.
- Use updated datasets for better results.
- Improve the model to reduce incorrect predictions.
- Try different prediction thresholds to improve malicious URL detection.

## Installation and Usage

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd phishing-detector
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Train the model

```bash
python train.py
```

### 5. Run the application

```bash
streamlit run app.py
```

Open the local URL shown in the terminal to use the application.

