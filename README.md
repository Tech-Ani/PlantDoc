# PlantDoc
 
This project implements an end-to-end deep learning pipeline using **MobileNetV2** (via transfer learning in TensorFlow/Keras) to identify and classify crop diseases from plant leaf images.

## 📌 Table of Contents
- [About the Project](#about-the-project)
- [Dataset](#dataset)
- [Project Structure](#project-structure)
- [Installation & Setup](#installation--setup)
- [Model Architecture](#model-architecture)
- [Training & Performance](#training--performance)
- [Usage and Inference](#usage-and-inference)
- [License](#license)

---

## 📖 About the Project
Early detection of plant diseases is crucial to minimizing crop loss and ensuring global food security. This repository utilizes transfer learning with a pre-trained **MobileNetV2** base to classify crop leaf health and disease states across various species.

## 📊 Dataset
This project supports and demonstrates training on two key datasets:
1. **PlantVillage Dataset**: A clean laboratory-setting dataset consisting of 54,305 color images across 38 distinct health and disease classes.
2. **PlantDoc Dataset**: A more challenging, real-world field dataset consisting of ~2,500 images across 28 classes, designed to test model robustness under natural environments.

## 📂 Project Structure
The project components are organized under Google Drive (`/MyDrive/PlantDoc`) as follows:
PlantDoc/ ├── dataset/ # Raw and processed leaf dataset ├── models/ # Saved .keras model files and class labels (class_names.json) ├── results/ # Accuracy and loss graphs, evaluation reports └── test_images/ # Unseen leaf images for pipeline validation


## 🛠️ Installation & Setup
To install the necessary dependencies, execute the following command in your Python environment:
```bash
 pip install tensorflow matplotlib numpy pandas scikit-learn opencv-python pillow
🧠 Model Architecture
Base Model: MobileNetV2 (Pre-trained on ImageNet, weights frozen during initial stage)
Preprocessing: Channel rescaling & normalization (via preprocess_input matching original MobileNetV2 inputs)
Augmentation: Spatial transformations applied on-the-fly (RandomFlip, RandomRotation, RandomZoom)
Head Classifier:
Global Average Pooling (2D)
Dropout layer (Rate: 0.2) to prevent overfitting
Dense output layer matching dataset class counts with Softmax activation
 
