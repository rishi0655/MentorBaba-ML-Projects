import torch
import torch.nn as nn
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, r2_score

# Step 1: Dataset
data = {
    'sleep_hours': [7, 8, 6, 9, 5, 7.5, 8.5, 6.5, 7, 8, 5.5, 9.5, 6, 7.5, 8],
    'daily_steps': [8000, 10000, 5000, 12000, 3000, 9000, 11000, 6000, 8500, 9500, 4000, 13000, 5500, 8800, 10500],
    'calories_intake': [2000, 2200, 2800, 1800, 3000, 2100, 1900, 2600, 2150, 2050, 2900, 1750, 2700, 2000, 2100],
    'bmi': [22.5, 21.8, 28.2, 20.1, 32.5, 23.1, 20.8, 26.8, 22.9, 21.5, 30.2, 19.5, 27.5, 22.0, 21.2]
}
df = pd.DataFrame(data)
print("Dataset created!")

# Step 2: Normalization
X = df[['sleep_hours', 'daily_steps', 'calories_intake']].values
y = df['bmi'].values
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
X_tensor = torch.FloatTensor(X_scaled)
y_tensor = torch.FloatTensor(y.reshape(-1, 1))

# Step 3: Model
class BMIPredictor(nn.Module):
    def __init__(self):
        super().__init__()
        self.linear = nn.Linear(3, 1)
    def forward(self, x):
        return self.linear(x)

model = BMIPredictor()
criterion = nn.MSELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

# Training
for epoch in range(1000):
    predictions = model(X_tensor)
    loss = criterion(predictions, y_tensor)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

print(f"Training complete! Final Loss: {loss.item():.4f}")

# Step 4: Evaluation
model.eval()
with torch.no_grad():
    train_predictions = model(X_tensor).numpy()

mse = mean_squared_error(y, train_predictions)
r2 = r2_score(y, train_predictions)
print(f"MSE: {mse:.4f}")
print(f"R² Score: {r2:.4f}")

# Step 5: Prediction
new_sample = np.array([[7, 7000, 2200]])
new_sample_scaled = scaler.transform(new_sample)
new_sample_tensor = torch.FloatTensor(new_sample_scaled)

with torch.no_grad():
    predicted_bmi = model(new_sample_tensor).item()

print(f"\nPrediction for (7 hours sleep, 7000 steps, 2200 calories):")
print(f"Predicted BMI: {predicted_bmi:.2f}")