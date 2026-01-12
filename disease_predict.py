import json
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# Load trained CNN model
model = load_model("plant_disease_cnn.h5")

# Load class labels
with open("class_labels.json") as f:
    class_labels = json.load(f)

# Reverse mapping: index → disease name
class_labels = {v: k for k, v in class_labels.items()}


def predict_plant_disease(img_path):
    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    predictions = model.predict(img_array)
    index = np.argmax(predictions)
    confidence = float(np.max(predictions))

    return {
        "prediction": class_labels[index],
        "confidence": confidence
    }
