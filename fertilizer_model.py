import pandas as pd
from sklearn.preprocessing import LabelEncoder

# Load dataset (used only for dropdown values)
data = pd.read_csv("Fertilizer.csv")
data.columns = data.columns.str.strip()

# Encode categorical values for UI dropdowns
le_soil = LabelEncoder()
le_crop = LabelEncoder()

le_soil.fit(data['Soil Type'])
le_crop.fit(data['Crop Type'])

def recommend_fertilizer(inputs):
    """
    inputs = [temperature, humidity, moisture,
              soil_type, crop_type,
              nitrogen, potassium, phosphorous]
    """

    N = inputs[5]   # Nitrogen
    K = inputs[6]   # Potassium
    P = inputs[7]   # Phosphorous

    if N > 30 and P < 10:
        return "Urea"
    elif P > 30:
        return "DAP"
    elif N < 10 and P < 10 and K < 10:
        return "10-10-10"
    elif N > 20 and P > 20:
        return "20-20"
    elif K > 20:
        return "MOP"
    else:
        return "14-35-14"

def get_soil_types():
    return list(le_soil.classes_)

def get_crop_types():
    return list(le_crop.classes_)
