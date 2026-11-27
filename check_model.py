import tensorflow as tf

model = tf.keras.models.load_model(
    "plant_disease_model.keras",
    custom_objects={
        "preprocess_input":
        tf.keras.applications.mobilenet_v2.preprocess_input
    },
    safe_mode=False
)

print("\n==============================")
print("MODEL LAYERS")
print("==============================")

for i, layer in enumerate(model.layers):
    print(i, layer.name, "->", layer.__class__.__name__)