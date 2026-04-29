import os
import keras

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model", "deepfake_model_patched.h5")

print("MODEL PATH:", MODEL_PATH)
print("FILE EXISTS:", os.path.exists(MODEL_PATH))

try:
    model = keras.models.load_model(MODEL_PATH, compile=False)
    print("MODEL LOADED SUCCESSFULLY")
except Exception as e:
    print("MODEL LOAD FAILED:")
    print(e)