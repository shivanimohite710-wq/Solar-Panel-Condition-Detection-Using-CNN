import cv2
import tensorflow as tf
import numpy as np

# Load the pre-trained model and labels
model = tf.keras.models.load_model('cnn_model1.h5')

# Load the labels
labels = {}
with open('labels1.txt', 'r') as f:
    for line in f:
        index, label = line.strip().split(': ')
        labels[int(index)] = label

# Function to preprocess the image for classification
def preprocess_image(img):
    img = cv2.resize(img, (150, 150))
    img = img.astype('float32') / 255.0
    img = np.expand_dims(img, axis=0)
    return img

# Initialize webcam or video capture (adjust the index or file path as needed)
cap = cv2.VideoCapture(0)  # Use 0 for webcam, or provide a path to a video file

if not cap.isOpened():
    print("Error: Could not open webcam or video file.")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Failed to capture image.")
        break

    # Preprocess the frame for prediction
    preprocessed_img = preprocess_image(frame)

    # Predict the class probabilities
    prediction = model.predict(preprocessed_img)
    class_index = np.argmax(prediction)
    class_label = labels[class_index]

    # Display the predicted class label
    cv2.putText(frame, class_label, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    # Display the resulting frame
    cv2.imshow('Solar Panel Fault Detection', frame)

    # Break the loop on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the webcam or video file and close the window
cap.release()
cv2.destroyAllWindows()
