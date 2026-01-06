import pickle

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("vectorizer.pkl", "rb") as f:
    vect = pickle.load(f)

email = "I am very disappointed and angry about your service."
vector = vect.transform([email])
result = model.predict(vector)[0]

print("Prediction:", result)
