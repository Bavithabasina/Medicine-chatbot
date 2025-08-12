import csv

def load_medicines(filename):
    medicines = []
    with open(filename, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            medicines.append(row)
    return medicines

def search_medicine(medicines, name):
    name = name.strip().lower()
    for med in medicines:
        if med['name'].lower() == name:
            print("\nHere’s what I found:")
            print(f"Name       : {med['name']}")
            print(f"Uses       : {med['uses']}")
            print(f"Dosage     : {med['dosage']}")
            print(f"Side Effects: {med['side_effects']}")
            print(f"Precautions: {med['precautions']}")
            return True
    print(f"Sorry, I couldn’t find any medicine named '{name}'. Please check the spelling or try another name.")
    return False

def main():
    print(" Hello! Welcome to your Medicine Chatbot.")
    medicines = load_medicines('medicines.csv')
    print(f"Loaded {len(medicines)} medicines. You can ask me about any medicine by name.")
    
    while True:
        user_input = input("\nPlease enter a medicine name: ").strip()
        if user_input.lower() == 'exit':
            print("Goodbye! Stay healthy")
            break
        elif user_input == '':
            print("Oops! You didn’t type anything. Please enter a medicine name.")
            continue
        else:
            search_medicine(medicines, user_input)

if __name__ == "__main__":
    main()
