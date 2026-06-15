#Main.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
# Step 1: Create a sample dataset
data = {
'bytes_sent': [200, 10000, 50, 8000, 300, 12000, 100, 50],
'duration': [2, 10, 1, 12, 3, 15, 2, 1],
'failed_logins': [0, 5, 0, 2, 0, 7, 0, 0],
'country': ['India', 'Russia', 'India', 'China', 'India', 'USA', 'India', 'India'],
'label': ['Normal', 'DDoS', 'Normal', 'Data Theft', 'Normal', 'Port Scan', 'Normal', 'Normal']
}

df = pd.DataFrame(data)

# Step 2: Preprocessing
df['country_code'] = df['country'].astype('category').cat.codes
X = df[['bytes_sent', 'duration', 'failed_logins', 'country_code']]
y = df['label']

# Step 3: Split the dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Step 4: Train the model

32

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Step 5: Evaluate the model
predictions = model.predict(X_test)
print("Classification Report:\n")
print(classification_report(y_test, predictions))

# Step 6: Predict new data
new_log = pd.DataFrame({
'bytes_sent': [9000],
'duration': [11],
'failed_logins': [3],
'country_code': [df['country'].astype('category').cat.categories.get_loc('China')]
})
prediction = model.predict(new_log)
print(f"\nPredicted Attack Type: {prediction[0]}")
def respond_to_data_theft(ip_address):
print (f"\n Data Theft Detected from IP: {ip_address}")
print (" Blocking source IP in firewall...")
print (" Revoking user credentials...")
print (" Restricting access to sensitive files...")
print (" Logging incident and notifying security team...")
print (" Response actions completed.\n")

# Simulate response
respond_to_data_theft("203.0.113.9")