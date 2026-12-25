import random
import string
import pandas as pd
import os


# 📌 Güvenlik seviyesine göre şifre oluşturma
def generate_password(length, include_upper=True, include_digit=True, include_special=True):
    lower = random.choice(string.ascii_lowercase)
    upper = random.choice(string.ascii_uppercase) if include_upper else ''
    digit = random.choice(string.digits) if include_digit else ''
    special = random.choice("!@#$%^&*()-_=+<>?/") if include_special else ''

    remaining_length = length - len(lower + upper + digit + special)
    all_chars = string.ascii_letters + string.digits + "!@#$%^&*()-_=+<>?/"
    remaining_chars = ''.join(random.choices(all_chars, k=remaining_length))

    password = list(lower + upper + digit + special + remaining_chars)
    random.shuffle(password)
    return ''.join(password)


# 📌 Güvenlik seviyesine göre veri üretme
def create_balanced_dataset(size_per_category=200000):
    data = []

    for _ in range(size_per_category):
        data.append({"Password": generate_password(random.randint(8, 10), include_upper=False, include_digit=False,
                                                   include_special=False), "Security_Level": "Very Weak"})
        data.append({"Password": generate_password(random.randint(8, 10), include_upper=True, include_digit=False,
                                                   include_special=False), "Security_Level": "Weak"})
        data.append({"Password": generate_password(random.randint(10, 12), include_upper=True, include_digit=True,
                                                   include_special=False), "Security_Level": "Moderate"})
        data.append({"Password": generate_password(random.randint(12, 14), include_upper=True, include_digit=True,
                                                   include_special=True), "Security_Level": "Strong"})
        data.append({"Password": generate_password(random.randint(14, 16), include_upper=True, include_digit=True,
                                                   include_special=True), "Security_Level": "Very Strong"})

    return pd.DataFrame(data)


# 📌 Veri setini oluştur ve kaydet
df = create_balanced_dataset()

# 📌 Şifre uzunluğu ve karakteristik özelliklerini ekleyelim
df["Length"] = df["Password"].apply(len)
df["Has_Uppercase"] = df["Password"].apply(lambda x: int(any(c.isupper() for c in x)))
df["Has_Digits"] = df["Password"].apply(lambda x: int(any(c.isdigit() for c in x)))
df["Has_Special"] = df["Password"].apply(lambda x: int(any(c in "!@#$%^&*()-_=+<>?/" for c in x)))

# 📌 Kaydetme işlemi
output_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "password_dataset.csv")
df.to_csv(output_path, index=False)

print(f"✅ Dengeli şifre veri seti oluşturuldu ve '{output_path}' dosyasına kaydedildi!")
