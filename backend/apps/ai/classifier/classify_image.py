import sys
import torch
from torchvision import transforms
from PIL import Image
from apps.ai.classifier.classifier_model import SimpleCNN

# Update this map if you add more classes
label_map = {0: "cat", 1: "dog"}

def classify_image(image_path):
    transform = transforms.Compose([
        transforms.Resize((64, 64)),
        transforms.ToTensor(),
    ])

    # Load image and convert to RGB to ensure 3 channels
    image = Image.open(image_path).convert("RGB")
    image_tensor = transform(image).unsqueeze(0)  # Shape: [1, 3, 64, 64]

    # Load the trained model
    model = SimpleCNN(num_classes=2)
    model.load_state_dict(torch.load("apps/ai/classifier/model.pt", map_location=torch.device("cpu")))
    model.eval()

    with torch.no_grad():
        output = model(image_tensor)
        prediction = torch.argmax(output, 1).item()

    print(f"✅ Predicted label: {label_map.get(prediction, 'unknown')}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python classify_image.py <image_path>")
        sys.exit(1)
    classify_image(sys.argv[1])
