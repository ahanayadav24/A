# a7 Rule-Based Expert System (Forward Chaining)
facts = {}
for s in ["fever", "cough", "sore throat", "breathing difficulty"]:
    facts[s] = input("Does the patient have " + s + "? (y/n): ") == "y"
rules = [(["fever", "cough"], "Possible respiratory infection"),
         (["fever", "sore throat"], "Possible throat infection"),
         (["breathing difficulty"], "Urgent medical check needed")]
print("Conclusions:")
for conditions, result in rules:  # forward chaining
    if all(facts[c] for c in conditions):
        print("-", result)
if not any(facts.values()):
    print("- No symptoms reported")
