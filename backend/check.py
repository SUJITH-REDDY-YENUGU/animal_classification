import os

print("MODEL_PATH from env:", os.getenv("MODEL_PATH"))

MODEL_PATH = os.getenv("MODEL_PATH")
if MODEL_PATH is None:
    raise ValueError("MODEL_PATH is not set in the environment.")

# Resolve absolute path relative to this file
MODEL_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", MODEL_PATH))
print("Resolved absolute MODEL_PATH:", MODEL_PATH)

if not os.path.isfile(MODEL_PATH):
    raise FileNotFoundError(f"Model file not found at: {MODEL_PATH}")