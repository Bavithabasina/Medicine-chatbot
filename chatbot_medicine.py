import csv
import streamlit as st

# Load medicines from CSV
def load_medicines(filename):
    medicines = []
    with open(filename, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            medicines.append(row)
    return medicines

# Search function
def search_medicine(medicines, name):
    name = name.strip().lower()
    for med in medicines:
        if med['name'].lower() == name:
            return med
    return None

# Streamlit UI
st.set_page_config(page_title="Medicine Chatbot")
st.title("Medicine Chatbot")
st.write("Type a medicine name to get details. Type 'exit' to close locally.")

medicines = load_medicines("medicines.csv")
st.success(f"Loaded {len(medicines)} medicines.")

user_input = st.text_input("Enter a medicine name:")

if user_input:
    if user_input.lower() == 'exit':
        st.warning("Goodbye! Stay healthy")
    else:
        result = search_medicine(medicines, user_input)
        if result:
            st.subheader(f"Details for {result['name']}")
            st.write(f"Uses: {result['uses']}")
            st.write(f"Dosage: {result['dosage']}")
            st.write(f"Side Effects: {result['side_effects']}")
            st.write(f"Precautions: {result['precautions']}")
        else:
            st.error(f"No medicine found with name '{user_input}'.")
