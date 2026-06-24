import pickle

# Load the saved model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

print("=" * 40)
print(" AI Study Advisor ")
print("=" * 40)

# Take input from user
hours = float(input("Hours studied per day: "))
prev_score = float(input("Previous exam score: "))
sleep = float(input("Sleep hours per night: "))
papers = float(input("Sample question papers practiced: "))

# Predict
predicted_score = model.predict([[hours, prev_score, sleep, papers]])[0]

print("\n" + "=" * 40)
print(f"Predicted Score: {predicted_score:.1f}")
print("=" * 40)

# Give advice
print("\nPersonalized Suggestions:")

if hours < 6:
    print(" → Try to study at least 6-7 hours/day to boost your score.")
else:
    print(" → Great study hours! Keep it up.")

if prev_score < 60:
    print(" → Focus on revising past topics to strengthen your foundation.")
else:
    print(" → Good previous score! Build on that momentum.")

if sleep < 7:
    print(" → You're sleeping less than 7 hours. Better sleep = better focus.")
else:
    print(" → Good sleep schedule. This helps memory and concentration.")

if papers < 3:
    print(" → Practice more sample papers — it strongly boosts performance!")
else:
    print(" → Great practice habit! Keep solving sample papers.")

print("\nKeep improving and you'll get there!")