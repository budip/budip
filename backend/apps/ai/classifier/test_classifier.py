import torch
from torchvision import transforms
from PIL import Image
from apps.ai.classifier.classifier_model import SimpleCNN
import os

# Set up paths
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pt")
IMAGE_PATH = os.path.join(os.path.dirname(__file__), "dog-05.jpg")  # Replace with your actual filename

# Image preprocessing
transform = transforms.Compose([
    transforms.Grayscale(),             # Convert to grayscale
    transforms.Resize((28, 28)),        # Resize to 28x28
    transforms.ToTensor(),              # Convert to tensor
    transforms.Normalize((0.1307,), (0.3081,))  # MNIST normalization
])

# Load image
image = Image.open(IMAGE_PATH).convert("L")
image = transform(image)
image = image.unsqueeze(0)  # Add batch dimension

# Load model
model = torch.load(MODEL_PATH)
model.eval()

# Predict
with torch.no_grad():
    output = model(image)
    predicted = output.argmax(1).item()
    print(f"✅ Predicted digit: {predicted}")