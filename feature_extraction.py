import re

def extract_features(url):
    features = []

    features.append(len(url))              # URL length
    features.append(url.count('.'))        # Dot count
    features.append(url.count('-'))        # Hyphen count
    features.append(url.count('@'))        # @ symbol count
    features.append(url.count('/'))        # Slash count
    features.append(len(re.findall(r'\d', url)))  # Digit count
    features.append(1 if url.startswith("https") else 0)  # HTTPS or not

    return features
