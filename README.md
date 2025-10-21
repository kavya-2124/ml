# Iris Flower Classifier Web App

A professional web application that classifies Iris flowers using a machine learning model built with Python (scikit-learn) and served via Flask. The frontend uses HTML and CSS for user-friendly interaction.

## Features

- User-friendly web interface to input flower features
- Real-time ML predictions using a trained Random Forest model
- Easy to clone, set up, and extend

## Project Structure

```
ml-web-app/
│
├── model/
│   └── train_model.py
│   └── iris_model.pkl
├── static/
│   └── style.css
├── templates/
│   └── index.html
├── app.py
├── requirements.txt
├── render.yaml
└── README.md
```

## Getting Started

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/ml-web-app.git
   cd ml-web-app
   ```

2. **Set up a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Train the model**
   ```bash
   python model/train_model.py
   ```

5. **Commit the trained model**
   ```bash
   git add model/iris_model.pkl
   git commit -m "Add trained model"
   git push
   ```

6. **Deploy on Render**
   - Go to [Render.com](https://render.com/)
   - Click “New Web Service” → “Connect GitHub” → select your repo
   - Set build command: `pip install -r requirements.txt`
   - Set start command: `gunicorn app:app`
   - Render will build and give you a public URL!

---

**Enjoy building and extending your professional ML web app!**