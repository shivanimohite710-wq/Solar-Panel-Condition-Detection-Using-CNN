# Solar Panel Condition Detection Using CNN

## About the Project
This project uses a Convolutional Neural Network (CNN) to identify different conditions of solar panels from images.

## Technologies Used
- Python
- TensorFlow and Keras
- OpenCV
- NumPy
- CNN (Deep Learning)

## Features
- Solar panel condition classification
- Image processing using OpenCV
- CNN-based prediction
- Real-time detection through webcam

## Classes Detected
1. Bird-drop
2. Clean
3. Dusty
4. Electrical-damage
5. Physical-Damage
6. Snow-Covered

## Model Performance
The trained model achieved **89.21% accuracy** on the test dataset containing 139 images.

## Project Files
- `Model_training.py` – Trains the CNN model.
- `Solar_Detection.py` – Performs real-time webcam detection.
- `labels1.txt` – Contains class labels.
- `cnn_model1.h5` – Trained CNN model.

## How to Run
1. Install the required libraries:
   `pip install -r requirements.txt`
2. Make sure the trained model and labels file are in the project folder.
3. Run:
   `python Solar_Detection.py`
4. Allow webcam access.
5. Press **Q** to close the webcam window.

## Author
Shivani Mohite