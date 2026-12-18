# a8 Bayesian Machine Fault Prediction
import pandas as pd
H, N, L, Y, X = "High", "Normal", "Low", "Yes", "No"
df = pd.DataFrame({
    "Temp":  [H, H, N, H, N, N, H, N, H, N, N, H],
    "Vib":   [H, H, L, H, L, L, H, L, H, L, L, H],
    "Fault": [Y, Y, X, Y, X, X, X, X, Y, Y, X, Y]})
evidence = (df["Temp"] == H) & (df["Vib"] == H)
p_fault = (df["Fault"] == Y).mean()  # prior
p_e_given_fault = evidence[df["Fault"] == Y].mean()  # likelihood
p_e = evidence.mean()  # evidence
posterior = p_e_given_fault * p_fault / p_e  # Bayes' theorem
print("P(Fault) =", round(p_fault, 3))
print("P(E | Fault) =", round(p_e_given_fault, 3))
print("P(E) =", round(p_e, 3))
print("P(Fault | E) =", round(posterior, 3))
print("Prediction:", "Faulty" if posterior > 0.5 else "Good")
