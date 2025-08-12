import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import confusion_matrix, classification_report, accuracy_score
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pickle
import os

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

try:
    df = pd.read_csv("model-training/datasetcreation/numerology_dataset.csv")
    print("Dataset loaded successfully.")
except FileNotFoundError:
    print("Error: 'numerology_dataset.csv' not found. Please run the dataset creation script first.")
    exit()

features = df[['LifePath', 'Expression', 'SoulUrge', 'Personality']]
labels = df['CareerPath']

label_encoder = LabelEncoder()
encoded_labels = label_encoder.fit_transform(labels)

X_train, X_test, y_train, y_test = train_test_split(features, encoded_labels, test_size=0.2, random_state=42)

print("\nData preparation complete.")

model_filename = 'knn_numerology_model.pkl'
encoder_filename = 'label_encoder.pkl'

if not os.path.exists(model_filename):
    print("\nTraining new KNN model...")
    knn_model = KNeighborsClassifier(n_neighbors=5)
    knn_model.fit(X_train, y_train)

    with open(model_filename, 'wb') as file:
        pickle.dump(knn_model, file)
    with open(encoder_filename, 'wb') as file:
        pickle.dump(label_encoder, file)
        
    print("KNN model training complete and saved.")
else:
    print(f"\nLoading existing KNN model from '{model_filename}'...")
    with open(model_filename, 'rb') as file:
        knn_model = pickle.load(file)
    with open(encoder_filename, 'rb') as file:
        label_encoder = pickle.load(file)
    print("Model and encoder loaded successfully.")

y_pred = knn_model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"\nModel accuracy on the test set: {accuracy:.2f}")

class_names = label_encoder.inverse_transform(np.arange(len(label_encoder.classes_)))

print("\n--- Classification Report ---")
print(classification_report(y_test, y_pred, target_names=class_names, zero_division=0))

print("\n--- Confusion Matrix Plot ---")
cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(12, 10))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=class_names, yticklabels=class_names)
plt.title('Confusion Matrix')
plt.xlabel('Predicted Label')
plt.ylabel('True Label')
plt.xticks(rotation=45, ha='right')
plt.yticks(rotation=0)
plt.tight_layout()
plt.show()

print("\n--- Scatter Plot of Features ---")
plt.figure(figsize=(14, 10))
sns.scatterplot(
    x='LifePath',
    y='Expression',
    hue='CareerPath',
    data=df,
    palette='tab10',
    s=100,
    style='CareerPath'
)
plt.title('Scatter Plot of LifePath vs. Expression Number by Career Path')
plt.xlabel('Life Path Number')
plt.ylabel('Expression Number')
plt.legend(title='Career Path', bbox_to_anchor=(1.05, 1), loc=2)
plt.tight_layout()
plt.show()

def predict_career_path(name, birthdate_str):
   
    new_life_path = calculate_life_path(birthdate_str)
    new_expression = calculate_expression_number(name)
    new_soul_urge = calculate_soul_urge(name)
    new_personality = calculate_personality_number(name)
    
    if new_life_path is None:
        print("Error: Invalid birthdate format. Please use 'YYYY-MM-DD'.")
        return

    new_data_point = np.array([[new_life_path, new_expression, new_soul_urge, new_personality]])
    
    predicted_label_encoded = knn_model.predict(new_data_point)
    
    predicted_career_path = label_encoder.inverse_transform(predicted_label_encoded)
    
    print("\n--- Prediction ---")
    print(f"Input Name: {name}")
    print(f"Input Birthdate: {birthdate_str}")
    print(f"Calculated Numerology Numbers: {new_data_point[0]}")
    print(f"Predicted Career Path: {predicted_career_path[0]}")
    
    return predicted_career_path[0]


if __name__ == "__main__":
    predict_career_path("vaishnavi nayak", "2004-08-08")
    predict_career_path("Michael Wilson", "1985-05-18")
