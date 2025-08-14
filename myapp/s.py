import spacy

# Load via string path if import method fails
# spacy.cli.download("en_core_web_sm")  # Ensures it's installed

# Load the English model
nlp = spacy.load("en_core_web_sm")

# Sample case text
text = """
On March 10, 2024, a robbery occurred at a residential property in downtown Chicago. The victim, a 35-year-old female, sustained severe injuries resulting in 3 months of physical recovery. In addition, material damage was estimated at $15,000, including stolen electronics and home appliances. Authorities have launched an investigation to apprehend the suspect."""

# Process the text
doc = nlp(text)

# Extract named entities
print("Named Entities, their labels, and positions:")
for ent in doc.ents:
    print(f"{ent.text} ({ent.label_}) - Start: {ent.start_char}, End: {ent.end_char}")
