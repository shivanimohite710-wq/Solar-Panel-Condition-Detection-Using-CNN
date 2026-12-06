# ☀️ Solar Panel Condition Detection Using CNN

### Deep Learning-Based Solar Panel Condition Classification

An intelligent image classification system that uses a **Convolutional Neural Network (CNN)** to identify different solar panel conditions. The project uses Python, TensorFlow and OpenCV to classify solar panel images and perform real-time webcam detection.

\<p align="center">   \<img src="assets/solar-panel-overview\.png" alt="Solar Panel Condition Detection Project Overview" width="100%"> \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)">   \<img src="[https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white](https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge\&logo=tensorflow\&logoColor=white)">   \<img src="[https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge\&logo=opencv\&logoColor=white)">   \<img src="[https://img.shields.io/badge/CNN-Deep%20Learning-purple?style=for-the-badge](https://img.shields.io/badge/CNN-Deep%20Learning-purple?style=for-the-badge)"> \</p>

## 📌 About the Project

This project uses a Convolutional Neural Network (CNN) to identify different conditions of solar panels from images.

Solar panels can be affected by dust, snow, bird droppings and physical or electrical damage. This system aims to classify these conditions using a trained deep learning model.

## ✨ Features

- Solar panel condition classification
- CNN-based image prediction
- Image processing using OpenCV
- Real-time detection through webcam
- Six different condition categories
- Pre-trained model for prediction

## 🔍 Classes Detected

| Class | Category          |
| ----- | ----------------- |
| 0     | Bird-drop         |
| 1     | Clean             |
| 2     | Dusty             |
| 3     | Electrical-damage |
| 4     | Physical-Damage   |
| 5     | Snow-Covered      |

## 📊 Model Performance

The trained CNN model was evaluated on a test dataset containing 139 images.

| Performance Metric     |     Result |
| ---------------------- | ---------: |
| Test Accuracy          | **89.21%** |
| Test Loss              |     0.4939 |
| Test Images            |        139 |
| Input Image Size       |  150 × 150 |
| Classification Classes |          6 |

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Deep Learning:** TensorFlow and Keras
- **Image Processing:** OpenCV and Pillow
- **Numerical Computing:** NumPy
- **Model Architecture:** Convolutional Neural Network (CNN)

## 📁 Project Structure

```text
Solar-Panel-Condition-Detection-Using-CNN/
│
├── Dataset_solar/
│   ├── Train_set/
│   └── Test_set/
│
├── Model_training.py
├── Solar_Detection.py
├── cnn_model1.h5
├── labels1.txt
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/shivanimohite710-wq/Solar-Panel-Condition-Detection-Using-CNN.git
```

**2. Open the project folder**

```bash
cd Solar-Panel-Condition-Detection-Using-CNN
```

**3. Install Git LFS**

The trained model and dataset use Git Large File Storage (LFS).

Install Git LFS from [https://git-lfs.com/](https://git-lfs.com/) and run:

```bash
git lfs install
git lfs pull
```

**4. Create a virtual environment**

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

## ▶️ How to Run

Run the detection application:

```bash
python Solar_Detection.py
```

1. Connect your webcam.
2. Run the Python script.
3. Allow webcam access.
4. Show a solar panel image or panel to the camera.
5. View the predicted condition on the screen.
6. Press **Q** to close the webcam window.

## 🧠 Model Information

- Model: Convolutional Neural Network (CNN)
- Input dimensions: 150 × 150 pixels
- Input channels: 3 (RGB)
- Output classes: 6
- Trained model file: `cnn_model1.h5`
- Class labels file: `labels1.txt`

## 🚀 Future Enhancements

- Improve model accuracy with additional training data.
- Develop a graphical user interface.
- Add image upload functionality.
- Generate condition detection reports.
- Explore automated solar panel inspection.

## 👩‍💻 Author

**Shivani Mohite**

B.Tech – Computer Science and Engineering

GitHub: [@shivanimohite710-wq](https://github.com/shivanimohite710-wq)

---

\<p align="center">
&#x20; ⭐ If you find this project interesting, don't forget to star the repository!
\</p>
