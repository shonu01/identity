import re
import spacy
from spacy.matcher import PhraseMatcher

# Load spaCy English model
nlp = spacy.load("en_core_web_sm")

# --- Paste your resume text here ---
resume_text = """
SHONU SUNIL
Software Developer & AI /ML Project Developer
‪+91 6238626861‬ | shonus537@gmail.com
GitHub: Github:shonu01 Linkedin : shonusunil

PROFESSIONAL SUMMARY
A proactive and articulate postgraduate MCA student with hands-on experience in full-stack development, passionate
about tech education and digital upskilling. Demonstrated leadership in delivering career-oriented sessions and building
impactful web projects. Eager to contribute and grow in dynamic environments.

KEY SKILLS
• Programming Languages: Java, Java Script, C++, PHP, HTML, CSS, Python .
• Full Stack Web Development (Django, React, FastAPI)
• Computer Vision (OpenCV, streamlit-cctv)
• Machine Learning Basics (scikit-learn, pandas, NumPy)
• Git & GitHub (Version Control, CI/CD basics)
• Operating Systems: Windows, Linux
• Database: MySQL, PostgreSQL
"""

# Run spaCy NLP pipeline
doc = nlp(resume_text)

# ----------------------------------------
# 💡 Custom Tech Terms Extraction
# ----------------------------------------

tech_terms = [
    "C++", "Python", "Java", "JavaScript", "PHP", "HTML", "CSS", "React", "Django", "FastAPI",
    "OpenCV", "NumPy", "pandas", "scikit-learn", "Git", "GitHub", "CI", "CI/CD",
    "Computer Vision", "Machine Learning", "Operating Systems", "MySQL", "PostgreSQL"
]

# Initialize matcher (case-insensitive)
matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
patterns = [nlp.make_doc(term) for term in tech_terms]
matcher.add("TECH_TERM", patterns)

# Apply matcher
matches = matcher(doc)
matched_terms = set()
for match_id, start, end in matches:
    span = doc[start:end]
    matched_terms.add(span.text.lower())  # normalize for comparison

# ----------------------------------------
# 🧾 Filtered Named Entity Recognition
# ----------------------------------------

allowed_labels = ["PERSON", "ORG", "GPE", "DATE"]

print("\n🧾 Named Entities in Resume (Filtered & Cleaned):\n")
print(f"{'Entity':<35} | {'Label'}")
print("-" * 50)

for ent in doc.ents:
    ent_text_clean = ent.text.strip("• ").strip()

    # Skip if:
    # - it's already in custom tech terms
    # - it's an email misclassified as PERSON
    # - contains numbers (like usernames/emails)
    if ent_text_clean.lower() in matched_terms:
        continue
    if ent.label_ == "PERSON" and "@" in ent_text_clean:
        continue
    if ent.label_ == "PERSON" and any(char.isdigit() for char in ent_text_clean):
        continue

    # Show only allowed entity labels
    if ent.label_ in allowed_labels:
        print(f"{ent_text_clean:<35} | {ent.label_}")

# ----------------------------------------
# ✅ Print Custom Tech Terms
# ----------------------------------------

print("\n💡 Custom Detected Technical Terms:")
for term in sorted(matched_terms):
    fixed_term = term.upper() if term in ['ci', 'ci/cd'] else term.title()
    print(" -", fixed_term)

# ----------------------------------------
# 📧 Email Extraction using regex
# ----------------------------------------

email_pattern = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"
emails = re.findall(email_pattern, resume_text)

print("\n📧 Email Addresses:")
for email in set(emails):  # remove duplicates
    print(" -", email)

# ----------------------------------------
# 📞 Phone Number Extraction (Indian format)
# ----------------------------------------

phone_pattern = r"\+91[-\s]?\d{10}"
phones = re.findall(phone_pattern, resume_text)

print("\n📞 Phone Numbers:")
for phone in set(phones):  # remove duplicates
    print(" -", phone)

"full explantion of code and comment what it meant by module wise'