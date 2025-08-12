from fastapi import FastAPI, HTTPException #build API,to send error repsonses
from pydantic import BaseModel # modelfor req validation
from typing import Optional #optional fields in request
import numpy as np # numerical operations
import pickle #load the trained model
import os #read env variables
import google.generativeai as genai #to connect to gemini api
from dotenv import load_dotenv #load environment variables
from fastapi.middleware.cors import CORSMiddleware #allow cross-origin req from frontend


load_dotenv() 
 
GEMINI_API_KEY=os.getenv('GEMINI_API_KEY')
genai.configure(api_key=GEMINI_API_KEY) #Configures the genai library with your key.


pythagorean_map = {
    'A': 1, 'J': 1, 'S': 1,
    'B': 2, 'K': 2, 'T': 2,
    'C': 3, 'L': 3, 'U': 3,
    'D': 4, 'M': 4, 'V': 4,
    'E': 5, 'N': 5, 'W': 5,
    'F': 6, 'O': 6, 'X': 6,
    'G': 7, 'P': 7, 'Y': 7,
    'H': 8, 'Q': 8, 'Z': 8,
    'I': 9, 'R': 9
}
vowels = "AEIOU"

def reduce_number(num):
    while num > 9 and num not in [11, 22]:
        num = sum(int(digit) for digit in str(num))
    return num

def calculate_life_path(birthdate_str):
    try:
        year, month, day = map(int, birthdate_str.split('-'))
        full_sum = year + month + day
        return reduce_number(full_sum)
    except ValueError:
        return None

def calculate_expression_number(name):
    name_sum = sum(pythagorean_map.get(letter, 0) for letter in name.upper() if letter.isalpha())
    return reduce_number(name_sum)

def calculate_soul_urge(name):
    vowel_sum = sum(pythagorean_map.get(letter, 0) for letter in name.upper() if letter in vowels)
    return reduce_number(vowel_sum)

def calculate_personality_number(name):
    consonant_sum = sum(pythagorean_map.get(letter, 0) for letter in name.upper() if letter not in vowels and letter.isalpha())
    return reduce_number(consonant_sum)

model_filename = 'knn_numerology_model.pkl'
encoder_filename = 'label_encoder.pkl'

if not os.path.exists(model_filename) or not os.path.exists(encoder_filename):
    raise FileNotFoundError("Model and/or encoder files not found. Please ensure 'knn_numerology_model.pkl' and 'label_encoder.pkl' are in the same directory.")

#loads trained KNN model and label encoder into memory
try:
    with open(model_filename, 'rb') as file:
        knn_model = pickle.load(file)
    with open(encoder_filename, 'rb') as file:
        label_encoder = pickle.load(file)
    print("Model and encoder loaded successfully.")
except Exception as e:
    raise Exception(f"Error loading model files: {e}")

#creates API instance
#enables CORS for frontend apps
app = FastAPI(
    title="Numerology Prediction API",
    description="A simple API to predict career paths based on numerology using a pre-trained KNN model.",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#Defines what data the /predict_career_path endpoint accepts.
class NumerologyInput(BaseModel):
    name: str
    birthdate: str  
   
    vehicle_no: Optional[str] = None
    phone_no: Optional[str] = None
    city_name: Optional[str] = None
    gender: Optional[str] = None
    employee_no: Optional[str] = None

#Sends your prompt to Gemini
#Returns the generated text
async def get_gemini_summary(prompt: str) -> str:
    
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")

        response = model.generate_content(prompt)

        return response.text or "The model returned an empty response."

    except Exception as e:
        print(f"Error generating content with Gemini: {e}")
        return "Failed to generate a summary due to an internal error."


@app.post("/predict_career_path")
async def predict_career_path(input_data: NumerologyInput):
    
    new_life_path = calculate_life_path(input_data.birthdate)
    new_expression = calculate_expression_number(input_data.name)
    new_soul_urge = calculate_soul_urge(input_data.name)
    new_personality = calculate_personality_number(input_data.name)

    if new_life_path is None:
        raise HTTPException(status_code=400, detail="Invalid birthdate format. Please use 'YYYY-MM-DD'.")

    new_data_point = np.array([[new_life_path, new_expression, new_soul_urge, new_personality]])
    predicted_label_encoded = knn_model.predict(new_data_point)
    predicted_career_path = label_encoder.inverse_transform(predicted_label_encoded)[0]


    prompt_details = {
        "Name": input_data.name,
        "Birthdate": input_data.birthdate,
        "Predicted Career Path": predicted_career_path,
        "Life Path Number": new_life_path,
        "Expression Number": new_expression,
        "Soul Urge Number": new_soul_urge,
        "Personality Number": new_personality,
        "Vehicle No": input_data.vehicle_no,
        "Phone No": input_data.phone_no,
        "City Name": input_data.city_name,
        "Gender": input_data.gender,
        "Employee No": input_data.employee_no,
    }
    
    prompt = (
        "Generate a personalized summary for a person based on all of the following details. "
        "Synthesize this information, focusing on key personality traits, potential life purpose, "
        "and how these details might influence their path. Keep the summary under 150 words. "
        "Here are the details:\n"
    )
    for key, value in prompt_details.items():
        if value:
            prompt += f"- {key}: {value}\n"
    
    personal_summary = await get_gemini_summary(prompt)

    return {
        "name": input_data.name,
        "birthdate": input_data.birthdate,
        "numerology_numbers": {
            "life_path": int(new_life_path),
            "expression": int(new_expression),
            "soul_urge": int(new_soul_urge),
            "personality": int(new_personality),
        },
        "predicted_career_path": predicted_career_path,
        "personal_summary": personal_summary,
    }
