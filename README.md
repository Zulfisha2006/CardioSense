# ❤️ CardioSense — Heart Disease Risk Assessment

CardioSense is an AI-powered web application that predicts the likelihood of heart disease based on clinical inputs. Built with Python and Streamlit, it provides instant risk assessments in a clean, professional interface.

> ⚠️ **Disclaimer:** CardioSense is intended for educational and informational purposes only. It is not a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare professional.

---

## 🖥️ Live Demo

https://cardiosense-ijhhjpkaentcqce7s64pfv.streamlit.app/Result

---

## ✨ Features

- 🔍 **Instant Risk Prediction** — Get your heart disease risk assessment in seconds
- 📋 **Detailed Result Report** — See a full breakdown of your clinical inputs alongside your result
- 💚 **Heart Health Guide** — Learn about each risk factor and how to improve your heart health
- 🕐 **Prediction History** — Track all predictions made during your session
- ℹ️ **About the Model** — Understand the data, algorithm, and features powering the predictions
- 🎨 **Professional UI** — Clean, responsive design with a consistent pink medical theme

---

## 🗂️ Project Structure

```
CardioSense/
│
├── app.py                        # Main entry point
├── requirements.txt              # Python dependencies
├── README.md                     # You are here
│
├── pages/
│   ├── 1_Home.py                 # Landing page
│   ├── 2_Prediction.py           # Prediction form
│   ├── 3_Result.py               # Result & report
│   ├── 4_Heart_Health_Guide.py   # Education & tips
│   ├── 5_About.py                # Model info
│   └── 6_History.py              # Session history
│
├── styles/
│   └── theme.css                 # Global pink theme styling
│
├── assets/
│   └── hero_image.jpg            # Hero image on home page
│
└── models/
    ├── knn_model.pkl             # Trained KNN model
    ├── scaler.pkl                # StandardScaler
    └── columns.pkl               # Expected feature columns
```

---

## ⚙️ Installation & Running Locally

### 1. Clone the repository
```bash
git clone https://github.com/your-username/CardioSense.git
cd CardioSense
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Add your model files
Place the following files inside the `models/` folder:
- `knn_model.pkl`
- `scaler.pkl`
- `columns.pkl`

### 4. Run the app
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## 🧠 Model Details

| Property | Details |
|---|---|
| Algorithm | K-Nearest Neighbours (KNN) |
| Dataset | Heart Disease UCI Dataset |
| Training Records | 918 patients |
| Features Used | 11 clinical markers |
| Preprocessing | StandardScaler + One-Hot Encoding |

### Clinical Features Used
- Age, Sex
- Chest Pain Type (ATA, NAP, ASY, TA)
- Resting Blood Pressure
- Cholesterol
- Fasting Blood Sugar
- Resting ECG
- Maximum Heart Rate
- Exercise Induced Angina
- Oldpeak (ST Depression)
- ST Slope

---

## 🚀 Deployment

This app is optimised for deployment on **Streamlit Cloud**.

### Steps:
1. Push your project to a GitHub repository
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repo
4. Set the main file path to `app.py`
5. Click **Deploy**

> Make sure all `.pkl` files are present in the `models/` folder before deploying.

---

## 📦 Dependencies

```
streamlit>=1.32.0
pandas>=1.5.0
scikit-learn>=1.2.0
joblib>=1.2.0
```

---

## 👨‍💻 Developer

Zulfisha Parveen 
- GitHub: [@your-username](https://github.com/Zulfisha2006)
- LinkedIn: [your-linkedin](https://www.linkedin.com/in/zulfisha-parveen-b09946354/)

---


