# a6 Propositional Logic: Campus Access Control
P = input("Valid ID card? (y/n): ") == "y"
Q = input("Registered in college? (y/n): ") == "y"
R = input("Campus open? (y/n): ") == "y"
S = input("Special permission? (y/n): ") == "y"
T = input("Security alert active? (y/n): ") == "y"
rule1 = P and Q and R and not T  # normal entry
rule2 = P and Q and S and not T  # special entry
print("Rule 1 (normal entry) :", rule1)
print("Rule 2 (special entry):", rule2)
print("ACCESS GRANTED" if rule1 or rule2 else "ACCESS DENIED")
