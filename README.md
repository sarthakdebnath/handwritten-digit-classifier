Handwritten Digit Classifier

A Deep Learning, ANN-based handwritten digit recognition application trained on the MNIST dataset using TensorFlow and Keras. The application provides an interactive graphical interface where users can draw digits using their mouse and receive predictions with confidence scores.


Features
• Handwritten digit recognition (0–9)
• Interactive drawing canvas
• Image preprocessing and normalization
• Digit prediction with confidence score
• Reusable pre-trained neural network
• Tkinter-based desktop interface


Tech Stack
• Python 3.13
• TensorFlow
• Keras
• NumPy
• Matplotlib
• Pillow
• Tkinter
• Jupyter Notebook


Model Architecture
• Flatten: 784 neurons, No activation
• Dense: 128 neurons, ReLU activation
• Dense: 32 neurons, ReLU activation
• Dense: 10 neurons, Softmax activation


Optimizer: Adam
Loss Function: Sparse Categorical Crossentropy
Dataset: MNIST


How It Works
1. The user draws a digit on the canvas.
2. The image is cropped, resized, and centered into a 28 x 28 image.
3. Pixel values are normalized.
4. The trained neural network generates class probabilities.
5. The predicted digit and confidence score are displayed.


Installation

Clone the repository and navigate to the project directory.

Install the required dependencies:
pip install -r requirements.txt

Run the application:
python app.py
Python 3.13 is recommended for the listed dependencies.

Future Improvements
• Convolutional Neural Network (CNN)
• Real-time digit prediction
• Probability visualization
• Improved image preprocessing
• Web-based deployment

Author
Sarthak Debnath
B.Tech Computer Science and Engineering (Data Science), VIT Chennai.