
import subprocess
import sys
import cv2
import numpy as np
import tensorflow as tf
import mysql.connector
import os

MODEL_PATH = "plant_disease_model.keras"
IMAGE_PATH = "test_pic/img3.jpg"

CONFIDENCE_THRESHOLD = 70.0

print("\n\n\n==============================")
print("LOADING MODEL.................")
print("==============================\n\n\n")

model = tf.keras.models.load_model(
    MODEL_PATH,
    custom_objects={
        "preprocess_input": tf.keras.applications.mobilenet_v2.preprocess_input
    },
    safe_mode=False
)

with open("class_names.txt", "r", encoding="utf-8") as file:
    classes = [line.strip() for line in file.readlines()]

print("\n\n\n==============================")
print("MODEL LOADED SUCCESSFULLY.....")
print("==============================\n")

image = cv2.imread(IMAGE_PATH)

if image is None:
    print("Error: Could not read image.")
    sys.exit()

print("==============================")
print("Image read successfully......")
print("==============================\n")

image = cv2.resize(image, (160, 160))
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
image = np.array(image)
image = np.expand_dims(image, axis=0)

print("==============================")
print("Making prediction...")
print("==============================\n")

prediction = model.predict(image, verbose=0)

predicted_class = int(np.argmax(prediction[0]))
confidence = float(prediction[0][predicted_class] * 100)

print("==============================")
print("PREDICTION RESULT")
print("==============================")

if confidence < CONFIDENCE_THRESHOLD:
    print("UNKNOWN/UNSUPPORTED LEAF")
    print("Confidence:", round(confidence, 2), "%")
    print("===========================")
    sys.exit()

predicted_disease = classes[predicted_class]

print("Disease:", predicted_disease)
print("Confidence:", round(confidence, 2), "%")

print("==============================")

class_id = predicted_class 

print("\n================================")
print("GENERATING SHORT REPORT...")
print("================================")

subprocess.run(
    [sys.executable, "generate_report.py", str(class_id)]
)

