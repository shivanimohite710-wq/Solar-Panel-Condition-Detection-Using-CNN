import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
import os

# Define the directory containing your dataset
dataset_dir = 'Dataset_solar'
model_output_path = 'cnn_model1.h5'
label_output_path = 'labels1.txt'

# Image dimensions
img_width, img_height = 150, 150
batch_size = 32
epochs = 25

# Create an ImageDataGenerator for preprocessing and augmentation
datagen = ImageDataGenerator(rescale=0.2, validation_split=0.2)
Train_data = r"C:\Users\Laptop Guru\Desktop\project\Solar fault detection\Dataset_solar\Train_set"
Test_data = r"C:\Users\Laptop Guru\Desktop\project\Solar fault detection\Dataset_solar\Test_set"

train_generator = datagen.flow_from_directory(
    Train_data,
    target_size=(img_width, img_height),
    batch_size=batch_size,
    class_mode='categorical',  # Changed to 'categorical' for multiclass classification
    subset='training'
)

validation_generator = datagen.flow_from_directory(
    Test_data,
    target_size=(img_width, img_height),
    batch_size=batch_size,
    class_mode='categorical',  # Changed to 'categorical' for multiclass classification
    subset='validation'
)

# Get the number of classes
num_classes = len(train_generator.class_indices)

# Save class labels to a file
with open(label_output_path, 'w') as f:
    for class_label, class_index in train_generator.class_indices.items():
        f.write(f"{class_index}: {class_label}\n")

# Build the CNN model
model = Sequential([
    Conv2D(32, (3, 3), activation='relu', input_shape=(img_width, img_height, 3)),
    MaxPooling2D(pool_size=(2, 2)),
    Conv2D(64, (3, 3), activation='relu'),
    MaxPooling2D(pool_size=(2, 2)),
    Conv2D(128, (3, 3), activation='relu'),
    MaxPooling2D(pool_size=(2, 2)),
    Flatten(),
    Dense(512, activation='relu'),
    Dropout(0.5),
    Dense(num_classes, activation='softmax')  # Use softmax for multiclass classification
])

model.compile(loss='categorical_crossentropy',  # Changed to 'categorical_crossentropy' for multiclass classification
              optimizer='adam',
              metrics=['accuracy'])

# Train the model
model.fit(
    train_generator,
    steps_per_epoch=train_generator.samples // batch_size,
    validation_steps=validation_generator.samples // batch_size,
    epochs=epochs,
    validation_data=validation_generator
)

# Save the model
model.save(model_output_path)

print(f"Model saved to {model_output_path}")
print(f"Labels saved to {label_output_path}")
