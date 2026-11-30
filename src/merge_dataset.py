import os
import shutil
import yaml
from pathlib import Path

# -----------------------------
# Project Paths
# -----------------------------

BASE_DIR = Path(r"C:\PublicSafetyAI")

RAW_DIR = BASE_DIR / "datasets" / "raw"
OUTPUT_DIR = BASE_DIR / "datasets" / "combined"

# -----------------------------
# Final Classes
# -----------------------------

FINAL_CLASSES = {
    "gun": 0,
    "heavy-weapon": 1,
    "knife": 2,
    "fire": 3,
    "smoke": 4
}

# -----------------------------
# Dataset Information
# -----------------------------

DATASETS = [
    {
        "folder": "gun",
        "mapping": {
            0: 0
        }
    },

    {
        "folder": "heavy_weapon",
        "mapping": {
            0: 1
        }
    },

    {
        "folder": "knife",
        "mapping": {
            0: 2
        }
    },

    {
        "folder": "fire_smoke",
        "mapping": {
            0: 3,
            1: 4
        }
    }
]


# -----------------------------
# Create Folder Structure
# -----------------------------

def create_folders():

    for split in ["train", "valid", "test"]:

        (OUTPUT_DIR / split / "images").mkdir(
            parents=True,
            exist_ok=True
        )

        (OUTPUT_DIR / split / "labels").mkdir(
            parents=True,
            exist_ok=True
        )



# -----------------------------
# Create data.yaml
# -----------------------------

def create_yaml():

    yaml_data = {

        "train": "train/images",

        "val": "valid/images",

        "test": "test/images",

        "nc": 5,

        "names": [
            "gun",
            "heavy-weapon",
            "knife",
            "fire",
            "smoke"
        ]
    }

    with open(
        OUTPUT_DIR / "data.yaml",
        "w"
    ) as f:

        yaml.dump(
            yaml_data,
            f,
            sort_keys=False
        )




# -----------------------------
# Merge Datasets
# -----------------------------

def merge_datasets():

    counters = {
        "train": 0,
        "valid": 0,
        "test": 0
    }

    for dataset in DATASETS:

        dataset_name = dataset["folder"]
        class_map = dataset["mapping"]

        print(f"\nProcessing {dataset_name}...")

        for split in ["train", "valid", "test"]:

            image_dir = RAW_DIR / dataset_name / split / "images"
            label_dir = RAW_DIR / dataset_name / split / "labels"

            images = sorted(image_dir.glob("*"))

            for image_path in images:

                if image_path.suffix.lower() not in [".jpg", ".jpeg", ".png"]:
                    continue

                counters[split] += 1

                new_name = (
                    f"{dataset_name}_{split}_{counters[split]:06d}"
                    f"{image_path.suffix.lower()}"
                )

                new_image = OUTPUT_DIR / split / "images" / new_name

                shutil.copy2(image_path, new_image)

                label_path = label_dir / (image_path.stem + ".txt")

                new_label = OUTPUT_DIR / split / "labels" / (Path(new_name).stem + ".txt")

                if not label_path.exists():
                    continue

                output_lines = []

                with open(label_path, "r") as f:

                    for line in f:

                        parts = line.strip().split()

                        if len(parts) != 5:
                            continue

                        old_class = int(parts[0])

                        if old_class not in class_map:
                            continue

                        new_class = class_map[old_class]

                        parts[0] = str(new_class)

                        output_lines.append(" ".join(parts))

                with open(new_label, "w") as f:

                    for line in output_lines:
                        f.write(line + "\n")



# -----------------------------
# Main
# -----------------------------

if __name__ == "__main__":

    print("=" * 60)
    print("Creating folders...")
    create_folders()

    print("Creating data.yaml...")
    create_yaml()

    print("Merging datasets...")
    merge_datasets()

    print("\nDataset merged successfully!")
    print("=" * 60)