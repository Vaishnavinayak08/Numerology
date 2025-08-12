import pandas as pd
import random
from datetime import date, timedelta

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


interpretations = {
    1: {
        "traits": "Ambitious, independent, a born leader, and a pioneer. They are highly determined, self-reliant, and possess a strong will. They are often original thinkers and innovators.",
        "careers": "Entrepreneur, CEO, manager, military leader, inventor, engineer, freelancer."
    },
    2: {
        "traits": "Cooperative, sensitive, and a natural diplomat. They are peacemakers who seek harmony and balance. They are intuitive, compassionate, and excellent at mediation and partnership.",
        "careers": "Counselor, diplomat, teacher, nurse, artist, musician, mediator."
    },
    3: {
        "traits": "Creative, social, and communicative. They are optimistic and charming, with a strong ability to express themselves. They enjoy being the center of attention and inspire others with their enthusiasm.",
        "careers": "Writer, public speaker, actor, performer, marketing specialist, designer, social media manager."
    },
    4: {
        "traits": "Practical, disciplined, and hardworking. They are builders and organizers, seeking stability and security. They are reliable, methodical, and excel at creating strong foundations.",
        "careers": "Architect, engineer, project manager, accountant, construction worker, farmer, urban planner."
    },
    5: {
        "traits": "Adventurous, adaptable, and a lover of freedom. They are curious and enjoy change, often seeking new experiences. They are versatile and have a hard time with routine and confinement.",
        "careers": "Journalist, travel agent, salesperson, explorer, public relations, consultant, entertainer."
    },
    6: {
        "traits": "Nurturing, responsible, and caring. They are highly compassionate and feel a strong sense of duty to others. They are family-oriented and find fulfillment in serving their community.",
        "careers": "Teacher, doctor, social worker, therapist, caregiver, homemaker, humanitarian."
    },
    7: {
        "traits": "Analytical, spiritual, and introspective. They are seekers of truth and knowledge, valuing wisdom over material possessions. They are often reserved and prefer solitude to study and contemplate.",
        "careers": "Scientist, researcher, philosopher, author, detective, spiritual guide, analyst."
    },
    8: {
        "traits": "Ambitious, powerful, and a natural leader in business. They are great organizers and have a talent for managing money and resources. They are goal-oriented and have a strong drive for success.",
        "careers": "CEO, financier, investment banker, real estate agent, judge, politician, entrepreneur."
    },
    9: {
        "traits": "Humanitarian, compassionate, and a visionary. They are old souls who care deeply for the world and its people. They are generous, self-sacrificing, and seek to make a positive impact.",
        "careers": "Philanthropist, human rights lawyer, activist, artist, professor, humanitarian aid worker, social reformer."
    },
    11: {
        "traits": "Highly intuitive, spiritual, and inspiring. They possess a high level of perception and are often called upon to be teachers or motivators. They are charismatic and have a unique vision.",
        "careers": "Spiritual leader, healer, motivational speaker, innovator, artist, clairvoyant."
    },
    22: {
        "traits": "The Master Builder. Practical idealists who can manifest grand visions into reality. They possess the intuition of the 11 and the practicality of the 4, capable of great achievements.",
        "careers": "Urban planner, CEO of a major non-profit, architect of a large-scale project, visionary leader."
    }
}

def reduce_number(num):
    while num > 9 and num not in [11, 22]:
        num = sum(int(digit) for digit in str(num))
    return num

def calculate_life_path(birthdate):
    full_sum = birthdate.year + birthdate.month + birthdate.day
    return reduce_number(full_sum)

def calculate_expression_number(name):
    name_sum = sum(pythagorean_map.get(letter, 0) for letter in name.upper() if letter.isalpha())
    return reduce_number(name_sum)

def calculate_soul_urge(name):
    vowel_sum = sum(pythagorean_map.get(letter, 0) for letter in name.upper() if letter in vowels)
    return reduce_number(vowel_sum)

def calculate_personality_number(name):
    consonant_sum = sum(pythagorean_map.get(letter, 0) for letter in name.upper() if letter not in vowels and letter.isalpha())
    return reduce_number(consonant_sum)


def generate_random_name():
    first_names = ["John", "Jane", "Michael", "Mary", "David", "Jennifer", "Chris", "Sarah"]
    last_names = ["Smith", "Jones", "Williams", "Brown", "Davis", "Miller", "Wilson", "Moore"]
    return f"{random.choice(first_names)} {random.choice(last_names)}"

def generate_random_birthdate():
    start_date = date(1950, 1, 1)
    end_date = date(2000, 12, 31)
    time_between_dates = end_date - start_date
    days_between_dates = time_between_dates.days
    random_number_of_days = random.randrange(days_between_dates)
    return start_date + timedelta(days=random_number_of_days)


def create_numerology_dataset(num_samples=1000):
    
    data = []
    
    for _ in range(num_samples):
        name = generate_random_name()
        birthdate = generate_random_birthdate()
        
        life_path = calculate_life_path(birthdate)
        expression = calculate_expression_number(name)
        soul_urge = calculate_soul_urge(name)
        personality = calculate_personality_number(name)
        
        
        main_interpretation = interpretations.get(life_path)
        
        if not main_interpretation:
            main_interpretation = interpretations.get(reduce_number(life_path))

        personality_trait = main_interpretation["traits"]
        career_path = main_interpretation["careers"]

        data.append({
            "name": name,
            "birthdate": birthdate,
            "LifePath": life_path,
            "Expression": expression,
            "SoulUrge": soul_urge,
            "Personality": personality,
            "PersonalityTrait": personality_trait,
            "CareerPath": career_path
        })
        
    df = pd.DataFrame(data)
    return df


if __name__ == "__main__":
    print("Generating a synthetic numerology dataset...")
    numerology_df = create_numerology_dataset(num_samples=2000)
    
    
    numerology_df.to_csv("numerology_dataset.csv", index=False)
    
    print("Dataset created successfully!")
    print(f"Saved to 'numerology_dataset.csv' with {len(numerology_df)} samples.")
    print("\nFirst 5 rows of the dataset:")
    print(numerology_df.head())