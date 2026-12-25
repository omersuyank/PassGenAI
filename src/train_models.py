import os
import joblib
import pandas as pd
import numpy as np
import string
import time
from tqdm import tqdm
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# 📌 Veri setini yükleme
input_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "password_dataset.csv")
df = pd.read_csv(input_path)

# 📌 Şifreleri sayısal hale getirme
def password_to_numeric(password, max_length=16):
    char_mapping = {char: idx + 1 for idx, char in enumerate(string.ascii_letters + string.digits + "!@#$%^&*()-_=+<>?/")}
    numeric_representation = [char_mapping.get(char, 0) for char in password]

    if len(numeric_representation) < max_length:
        numeric_representation += [0] * (max_length - len(numeric_representation))
    else:
        numeric_representation = numeric_representation[:max_length]

    return numeric_representation

# 📌 Bağımsız değişkenleri sayısallaştır
X = np.array(df["Password"].apply(password_to_numeric).tolist())
y = np.array(df["Security_Level"].astype("category").cat.codes)

# 📌 Veriyi eğitim ve test setlerine ayırma
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# 📌 Kullanılacak modeller
models = {
    "RandomForest": RandomForestClassifier(n_estimators=100, random_state=42),
    "LogisticRegression": LogisticRegression(max_iter=1000)
}

# 📌 Model klasörünü oluştur
model_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "models")
os.makedirs(model_dir, exist_ok=True)

# 📌 Eğitim döngüsü
num_epochs = 5
for name, model in models.items():
    print(f"\n🔍 {name} modeli eğitiliyor...\n")

    for epoch in tqdm(range(1, num_epochs + 1), desc=f"📈 {name} Eğitimi", unit="epoch"):
        model.fit(X_train, y_train)
        predictions = model.predict(X_test)

        accuracy = accuracy_score(y_test, predictions)
        print(f"  🔹 {epoch}. Epoch - 🎯 Doğruluk: {accuracy:.4f}")

    model_path = os.path.join(model_dir, f"{name}.pkl")
    joblib.dump(model, model_path)
    print(f"💾 {name} modeli kaydedildi: {model_path}")
