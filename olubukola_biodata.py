# This program collects biodata information (name, age and gender) from users and stores in a structured format. It terminates when a secret message has been passed or reached a desired lenght of number of users.

from typing import Dict, List, Optional

SECRET_MESSAGE = "STOP"
MAX_USERS = 10

def normalize_gender(gender_raw: str) -> str:
    #Normalizes free-text gender to 'Male' or 'Female' when obvious; otherwise Title Case as entered.
    g = gender_raw.strip().lower()
    if g in ("m", "male"):
        return "Male"
    if g in ("f", "female"):
        return "Female"
    return gender_raw.strip().title()

# Validates and reads age input.
def read_age(prompt: str = "Enter your age: ") -> int:    
    while True:
        raw = input(prompt).strip()
        try:
            age = int(raw)
        except ValueError:
            print(f"Invalid age input: '{raw}'. Please enter a whole number.")
            continue
        if age < 3 or age > 120:
            print(f"{age} is not a valid age for this biodata list. Please enter a value between 3 and 120.")
            continue
        return age
    
# Now we map an age to a category.
def age_category(age: int) -> str:
    if 3 <= age <= 12:
        return "Child"
    elif 13 <= age <= 19:
        return "Teenager"
    elif 20 <= age <= 39:
        return "Young Adult"
    elif 40 <= age <= 64:
        return "Middle Aged"
    else:   
        return "Senior"

# Now we collect biodata for users
def user_biodata() -> Optional[Dict[str, object]]:
    name = input("Enter your name (firstname, lastname) or type STOP to finish: ").strip()
    if name.upper() == SECRET_MESSAGE:
        return None

    age = read_age("Enter your age: ")
    gender = input("Enter your gender: ")
    gender_norm = normalize_gender(gender)

    return {"name": name, "age": age, "gender": gender_norm}

# This is the main loop that collects biodata entries.
def main() -> List[Dict[str, object]]:
    biodata_list: List[Dict[str, object]] = []
    while len(biodata_list) < MAX_USERS:
        record = user_biodata()
        if record is None:
            print("Message received. Terminating input.")
            break
        # Categorize immediately after validation to keep data coherent
        record["age_category"] = age_category(int(record["age"]))
        biodata_list.append(record)
    return biodata_list

if __name__ == "__main__":
    biodata_list = main()

    # Build final_dictionary keyed by name
    final_dictionary: Dict[str, List[object]] = {}
    for biodata in biodata_list:
        key = biodata["name"]
        age_integer = int(biodata["age"])
        age_category_str = str(biodata["age_category"])
        gender_str = str(biodata["gender"])
        final_dictionary[key] = [age_integer, age_category_str, gender_str]

    # Print output
    print("\nCollected Biodata:")
    if not final_dictionary:
        print("(no entries)")
    else:
        for name, details in final_dictionary.items():
            print(f"Name: {name}, Age: {details[0]}, Age Category: {details[1]}, Gender: {details[2]}")
# End of biodata program