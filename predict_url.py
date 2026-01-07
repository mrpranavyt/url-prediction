import joblib
from feature_extraction import extract_features

model = joblib.load("url_model.pkl")

url = input("Enter URL: ")
features = extract_features(url)

prediction = model.predict([features])[0]

if prediction == 0:
    print("✅ Safe URL")
else:
    print("🚨 Unsafe URL")
