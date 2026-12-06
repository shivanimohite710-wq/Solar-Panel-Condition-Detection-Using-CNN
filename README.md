# ☀️ Solar Panel Condition Detection Using CNN

## 📌 About the Project

This project uses a **Convolutional Neural Network (CNN)** to identify different conditions of solar panels from images. It uses deep learning and image processing techniques to classify solar panel conditions and perform real-time detection through a webcam.

## 🖼️ Project Output

![Solar Panel Condition Detection Output](assets/solar-panel-overview.png)

*Illustrative output showing the six solar panel condition categories and an example detection interface.*

## 🛠️ Technologies Used

- Python
- TensorFlow and Keras
- OpenCV
- NumPy
- CNN (Deep Learning)

## ✨ Features

- Solar panel condition classification
- Image processing using OpenCV
- CNN-based prediction
- Real-time detection through webcam
- Classification of six solar panel conditions

## 🔍 Classes Detected

1. Bird-drop
2. Clean
3. Dusty
4. Electrical-damage
5. Physical-Damage
6. Snow-Covered

## 📊 Model Performance

The trained model achieved **89.21% accuracy** on the test dataset containing 139 images.

## 📁 Project Files

- `Model_training.py` – Trains the CNN model.
- `Solar_Detection.py` – Performs real-time webcam detection.
- `labels1.txt` – Contains class labels.
- `cnn_model1.h5` – Trained CNN model.
- `requirements.txt` – Contains required Python libraries.

## ▶️ How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/shivanimohite710-wq/Solar-Panel-Condition-Detection-Using-CNN.git
   ```

2. Install Git LFS and download the large project files:

   ```bash
   git lfs install
   git lfs pull
   ```

3. Install the required libraries:

   ```bash
   pip install -r requirements.txt
   ```

4. Make sure the trained model and labels file are in the project folder.

5. Run:

   ```bash
   python Solar_Detection.py
   ```

6. Allow webcam access.

7. Press **Q** to close the webcam window.

## 👩‍💻 Author

**Shivani Mohite**

B.Tech – Computer Science and Engineering

[GitHub Profile](https://github.com/shivanimohite710-wq)
