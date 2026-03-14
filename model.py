import numpy as np
import tensorflow as tf
from tensorflow import keras

X = np.load("X.npy")
y = np.load("y.npy")

model = keras.Sequential([
    keras.layers.Conv2D(64, (3,3), activation='relu', input_shape=(8,8,12)),
    keras.layers.Conv2D(128, (3,3), activation='relu'),
    keras.layers.Flatten(),
    keras.layers.Dense(256, activation='relu'),
    keras.layers.Dense(4096, activation='softmax')
])

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

model.fit(X, y, epochs=5, batch_size=256)

model.save("chess_model.keras")
print("Model saved!")