# Numerology AI: Career Path & Personality Predictor

This full-stack project leverages numerology, machine learning, and generative AI to create a personalized experience for users. It predicts potential career paths based on an individual's name and birthdate and generates a unique personality summary using Google's Gemini AI.

## Features

- **Machine Learning Model**: A K-Nearest Neighbors (KNN) model trained to predict career paths from numerological data.
- **Generative AI Integration**: Uses Google's Gemini AI to synthesize user data into a rich, personalized summary.
- **High-Performance Backend**: A robust API built with FastAPI, serving predictions and AI-generated content efficiently.
- **Cross-Platform Mobile App**: A sleek and intuitive mobile application built with React Native and Expo, ensuring a great user experience on both iOS and Android.
- **Automated Workflow**: The project is structured for a clear and automated workflow, from dataset creation to final prediction.

---

## Tech Stack

- **Backend**: FastAPI, Python
- **Machine Learning**: Scikit-learn, Pandas, NumPy
- **Generative AI**: Google Generative AI (Gemini)
- **Mobile App**: React Native, Expo
- **Deployment**: OnRender (for API)

---

## Project Structure

The repository is organized into three main directories, each responsible for a different part of the stack.

```
.
├── api/
│   ├── main.py             # FastAPI application logic
│   └── requirements.txt    # Python dependencies for the API
│
├── App/
│   └── numerology-app/     # React Native project folder
│       ├── App.js          # Main application component
│       └── ...             # Other React Native files
│
├── model-training/
│   ├── datasetcreation/
│   │   ├── dataset-create.py       # Script to generate the dataset
│   │   └── numerology_dataset.csv  # The generated dataset
│   │
│   └── model/
│       ├── model_create.py         # Script to train the KNN model
│       ├── knn_numerology_model.pkl # The serialized trained model
│       └── label_encoder.pkl       # The serialized label encoder
│
└── requirements.txt        # Python dependencies for model training
```

---

## Setup and Installation

Follow these steps to set up and run the project locally.

### 1. Model Training

First, you need to generate the dataset and train the model.

- **Navigate to the model training directory:**
  ```bash
  cd model-training
  ```
- **Install dependencies:**
  ```bash
  pip install -r ../requirements.txt
  ```
- **Create the dataset:**
  ```bash
  python datasetcreation/dataset-create.py
  ```
  This will create `numerology_dataset.csv`.
- **Train the model:**
  ```bash
  python model/model_create.py
  ```
  This will generate `knn_numerology_model.pkl` and `label_encoder.pkl`.

### 2. Backend API

Next, set up the FastAPI server.

- **Move the model files:** Copy `knn_numerology_model.pkl` and `label_encoder.pkl` from `model-training/model/` into the `api/` directory.
- **Navigate to the API directory:**
  ```bash
  cd api
  ```
- **Install API dependencies:**
  ```bash
  pip install -r requirements.txt
  ```
- **Create an environment file:** Create a `.env` file inside the `api/` directory and add your Google Gemini API key:
  ```
  GEMINI_API_KEY="YOUR_GEMINI_API_KEY_HERE"
  ```

### 3. Frontend Mobile App

Finally, set up the React Native application.

- **Navigate to the app directory:**
  ```bash
  cd App/numerology-app
  ```
- **Install Node.js dependencies:**
  ```bash
  npm install
  ```
- **Update the API URL:** Open `App.js` and ensure the `API_URL` constant points to your local server's address (e.g., `http://127.0.0.1:8000`).

---

## How to Run

### 1. Start the Backend API

- From the `api/` directory, run the following command to start the Uvicorn server:
  ```bash
  uvicorn main:app --reload
  ```
- The API will be running at `http://127.0.0.1:8000`.
- You can access the interactive API documentation at `http://127.0.0.1:8000/docs`.

### 2. Start the Mobile App

- From the `App/numerology-app/` directory, start the Expo development server:
  ```bash
  npx expo start
  ```
- Scan the QR code with the Expo Go app on your mobile device to launch the application.

---

## API Endpoint

The primary endpoint for the application.

### `POST /predict_career_path`

- **Description**: Calculates numerology numbers, predicts a career path, and generates a personalized summary.
- **Request Body**:
  ```json
  {
    "name": "John Smith",
    "birthdate": "1990-12-25",
    "vehicle_no": "KA01AB1234",
    "phone_no": "9876543210",
    "city_name": "Bengaluru",
    "gender": "Male",
    "employee_no": "E12345"
  }
  ```
- **Success Response (200 OK)**:
  ```json
  {
    "name": "John Smith",
    "birthdate": "1990-12-25",
    "numerology_numbers": {
      "life_path": 2,
      "expression": 3,
      "soul_urge": 6,
      "personality": 6
    },
    "predicted_career_path": "Counselor, diplomat, teacher, nurse, artist, musician, mediator.",
    "personal_summary": "Based on your details, you appear to be a natural diplomat and peacemaker..."
  }
  ```
