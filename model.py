from sklearn.tree import DecisionTreeClassifier

X = [
    [22, 25000, 40],
    [45, 80000, 90],
    [30, 40000, 50],
    [50, 100000, 95],
    [23, 20000, 30]
]

y = [
    "Normal",
    "Premium",
    "Normal",
    "Premium",
    "Low"
]

model = DecisionTreeClassifier()
model.fit(X, y)

def predict_customer(age, salary, spending):
    prediction = model.predict([[age, salary, spending]])
    return prediction[0]