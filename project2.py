# Rule-Based Expert System - Medical Diagnosis
# Syntecxhub AI Internship - Shashwat Khandelwal

# ── RULES DATABASE ──────────────────────────
rules = [
    {
        "conditions": ["fever", "cough", "cold"],
        "conclusion": "Flu",
        "reasoning": "Fever + Cough + Cold commonly indicate Flu"
    },
    {
        "conditions": ["fever", "headache", "rash"],
        "conclusion": "Dengue",
        "reasoning": "Fever + Headache + Rash are key indicators of Dengue"
    },
    {
        "conditions": ["cough", "chest_pain", "breathlessness"],
        "conclusion": "Pneumonia",
        "reasoning": "Cough + Chest Pain + Breathlessness suggest Pneumonia"
    },
    {
        "conditions": ["fever", "sweating", "chills"],
        "conclusion": "Malaria",
        "reasoning": "Fever + Sweating + Chills are classic Malaria symptoms"
    },
    {
        "conditions": ["headache", "nausea", "sensitivity_to_light"],
        "conclusion": "Migraine",
        "reasoning": "Headache + Nausea + Sensitivity to Light indicate Migraine"
    },
    {
        "conditions": ["sore_throat", "fever", "swollen_glands"],
        "conclusion": "Tonsillitis",
        "reasoning": "Sore Throat + Fever + Swollen Glands suggest Tonsillitis"
    },
    {
        "conditions": ["stomach_pain", "nausea", "vomiting"],
        "conclusion": "Food Poisoning",
        "reasoning": "Stomach Pain + Nausea + Vomiting indicate Food Poisoning"
    },
]

# ── FORWARD CHAINING ENGINE ──────────────────
def run_expert_system(user_symptoms):
    print("\n" + "="*50)
    print("   INFERENCE ENGINE - REASONING STEPS")
    print("="*50)
    
    conclusions = []
    
    for rule in rules:
        matched = all(symptom in user_symptoms for symptom in rule["conditions"])
        
        print(f"\n🔍 Checking rule → {rule['conclusion']}")
        print(f"   Required : {rule['conditions']}")
        print(f"   Matched  : {matched}")
        
        if matched:
            print(f"   ✅ RULE FIRED: {rule['reasoning']}")
            conclusions.append(rule["conclusion"])
    
    return conclusions

# ── MAIN PROGRAM ─────────────────────────────
def main():
    print("="*50)
    print("   RULE-BASED MEDICAL EXPERT SYSTEM")
    print("   Syntecxhub AI Internship")
    print("="*50)
    
    print("\nAvailable symptoms you can enter:")
    all_symptoms = [
        "fever", "cough", "cold", "headache", "rash",
        "chest_pain", "breathlessness", "sweating", "chills",
        "nausea", "sensitivity_to_light", "sore_throat",
        "swollen_glands", "stomach_pain", "vomiting"
    ]
    print(", ".join(all_symptoms))
    
    print("\nEnter your symptoms separated by commas:")
    print("Example: fever, cough, cold")
    
    user_input = input("\nYour symptoms: ").strip().lower()
    user_symptoms = [s.strip().replace(" ", "_") for s in user_input.split(",")]
    
    print(f"\n📋 Symptoms recorded: {user_symptoms}")
    
    results = run_expert_system(user_symptoms)
    
    print("\n" + "="*50)
    print("   DIAGNOSIS RESULTS")
    print("="*50)
    
    if results:
        print(f"\n🩺 Based on your symptoms, possible condition(s):")
        for r in results:
            print(f"   → {r}")
        print("\n⚠️  Please consult a real doctor for proper diagnosis.")
    else:
        print("\n❌ No matching condition found for given symptoms.")
        print("   Please check your symptoms or consult a doctor.")

if __name__ == "__main__":
    main()