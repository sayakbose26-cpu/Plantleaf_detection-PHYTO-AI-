import tensorflow as tf

DATASET_PATH = "dataset/plantvillage"

IMAGE_SIZE = (160, 160)
BATCH_SIZE = 16
INITIAL_EPOCHS = 8
EPOCHS = 10

print("Loading dataset...")

train_data = tf.keras.utils.image_dataset_from_directory(
    DATASET_PATH,
    validation_split=0.2,
    subset="training",
    seed=123,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE
)

validation_data = tf.keras.utils.image_dataset_from_directory(
    DATASET_PATH,
    validation_split=0.2,
    subset="validation",
    seed=123,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE
)

class_names = train_data.class_names

print("\nClasses found:")
for i, name in enumerate(class_names):
    print(i, "=", name)

print("\nNumber of classes:", len(class_names))

if len(class_names) != 106:
    print("ERROR: Dataset does not contain exactly 106 classes.")
    exit()

AUTOTUNE = tf.data.AUTOTUNE

train_data = train_data.prefetch(buffer_size=AUTOTUNE)
validation_data = validation_data.prefetch(buffer_size=AUTOTUNE)

print("\nLoading existing model...")

model = tf.keras.models.load_model(
    "plant_disease_model.keras",
    custom_objects={
        "preprocess_input":
        tf.keras.applications.mobilenet_v2.preprocess_input
    },
    safe_mode=False
)

print("Existing model loaded successfully.")

model.summary()

print("\nStarting training...\n")

history = model.fit(
    train_data,
    validation_data=validation_data,
    initial_epoch=INITIAL_EPOCHS,
    epochs=EPOCHS
)

print("\nTraining completed.")

model.save("plant_disease_model.keras")

with open("class_names.txt", "w") as file:
    for name in class_names:
        file.write(name + "\n")

print("Model saved as plant_disease_model.keras")
print("Class names saved as class_names.txt")