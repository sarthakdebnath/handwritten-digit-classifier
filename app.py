
import tkinter as tk
import numpy as np
from PIL import Image, ImageDraw
from tensorflow.keras.models import load_model

# Load trained model
model = load_model("digit_model.keras")

# Create application window
root = tk.Tk()
root.title("Handwritten Digit Classifier")
root.geometry("400x480")

# Create drawing canvas
canvas = tk.Canvas(root, width=280, height=280, bg="black")
canvas.pack(pady=20)

# Create image to store drawing
image = Image.new("L", (280, 280), 0)
draw = ImageDraw.Draw(image)

# Draw using mouse
def paint(event):
    x, y = event.x, event.y
    r = 10

    canvas.create_oval(
        x-r, y-r, x+r, y+r,
        fill="white", outline="white"
    )

    draw.ellipse(
        [x-r, y-r, x+r, y+r],
        fill=255
    )

canvas.bind("<Button-1>", paint)
canvas.bind("<B1-Motion>", paint)

# Predict digit
def predict():
    if image.getbbox() is None:
        result.config(text="Draw a digit first!")
        return

    # Crop and resize the digit
    img = image.crop(image.getbbox())
    img.thumbnail((20, 20), Image.Resampling.LANCZOS)

    # Center digit in a 28x28 image
    final_img = Image.new("L", (28, 28), 0)
    x = (28 - img.width) // 2
    y = (28 - img.height) // 2
    final_img.paste(img, (x, y))

    # Normalize pixel values
    img_array = np.array(final_img) / 255.0

    # Add batch dimension
    img_array = img_array.reshape(1, 28, 28)

    # Predict
    probabilities = model.predict(img_array, verbose=0)

    digit = np.argmax(probabilities)
    confidence = np.max(probabilities) * 100

    result.config(
        text=f"Prediction: {digit}\nConfidence: {confidence:.2f}%"
    )

# Clear drawing
def clear():
    canvas.delete("all")
    draw.rectangle([0, 0, 280, 280], fill=0)
    result.config(text="Draw a digit")

# Buttons
tk.Button(root, text="Predict", command=predict,
          width=15).pack(pady=5)

tk.Button(root, text="Clear", command=clear,
          width=15).pack(pady=5)

# Display prediction
result = tk.Label(root, text="Draw a digit",
                  font=("Arial", 16))
result.pack(pady=10)

root.mainloop()
