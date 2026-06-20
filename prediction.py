# prediction.py

import pandas as pd
import joblib  # for loading the saved model

# =========================
# Load the trained model
model_path = "../models/blackfriday_sell_model_subset.pkl"  # path to your model folder
model = joblib.load(model_path)
print("Model loaded successfully!")

# =========================
# Load new data for prediction
# Replace this with your actual new data CSV
data_path = "../dataset/cleaned_black_friday.csv"  # example path
new_data = pd.read_csv(data_path)

# =========================
# Make predictions
predictions = model.predict(new_data)

# =========================
# Save predictions to CSV (optional)
output_path = "../dataset/predictions.csv"
pd.DataFrame(predictions, columns=["Predicted"]).to_csv(output_path, index=False)
print(f"Predictions saved to {output_path}")

# =========================
# Print predictions (optional)
print("Predictions:")
print(predictions)
