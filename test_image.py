import cv2
import numpy as np
import tensorflow as tf

MODEL_PATH = "plant_disease_model.keras"
IMAGE_PATH = "test_pic/images (1).jpg"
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

with open("class_names.txt", "r") as file:
    classes = [line.strip() for line in file.readlines()]
print("\n\n\n==============================")
print("MODEL LOADED SUCCESSFULLY.....")
print("==============================\n")

image = cv2.imread(IMAGE_PATH)

if image is None:
    print("Error: Could not read image.")
    exit()
print("==============================")
print("Image read successfully......")
print("==============================\n")

image = cv2.resize(image, (160, 160))

image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

image = np.array(image)

image = np.expand_dims(image, axis=0)
print("\n==============================")
print("Making prediction...")
print("==============================\n")

prediction = model.predict(image, verbose=0)

predicted_class = np.argmax(prediction[0])

confidence = prediction[0][predicted_class] * 100

print("\n==============================")
print("PREDICTION RESULT")
print("==============================")

if confidence < CONFIDENCE_THRESHOLD:
    print("UNKNOWN/UNSUPPORTED LEAF")
    print("Confidence:", round(confidence, 2), "%")
    print("===========================")
    exit()

print("Disease:", classes[predicted_class])

print("Confidence:", round(confidence, 2), "%")
print("==============================")
prediction = model.predict(image, verbose=0)

top5 = np.argsort(prediction[0])[-5:][::-1]

print("\n==============================")
print("TOP 5 PREDICTIONS")
print("==============================")

for i in top5:
    print(
        classes[int(i)],
        ":",
        round(float(prediction[0][i] * 100), 2),
        "%"
    )