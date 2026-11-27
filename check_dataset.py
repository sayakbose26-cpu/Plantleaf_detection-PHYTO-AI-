import os

DATASET_PATH = "dataset/plantvillage"

print("Checking PlantVillage dataset...\n")

if not os.path.exists(DATASET_PATH):
    print("Dataset folder not found!")
    exit()

classes = sorted(os.listdir(DATASET_PATH))

print("Classes found:")
print()

total_images = 0

for class_name in classes:
    folder_path = os.path.join(DATASET_PATH, class_name)

    if os.path.isdir(folder_path):
        images = [
            file for file in os.listdir(folder_path)
            if file.lower().endswith((".jpg", ".jpeg", ".png", ".bmp"))
        ]

        print(f"{class_name}: {len(images)} images")
        total_images += len(images)

print()
print("Total classes:", len(classes))
print("Total images:", total_images)
print("\nDataset check completed.")