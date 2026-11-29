import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets, transforms
from torch.utils.data import DataLoader
from apps.ai.classifier.classifier_model import SimpleCNN
from apps.ai.classifier.classifier_utils import save_model

def train():
    print("🔄 Loading cat/dog data...")

    transform = transforms.Compose([
        transforms.Resize((64, 64)),
        transforms.ToTensor(),
    ])

    train_dir = "data/train"
    val_dir = "data/val"

    train_dataset = datasets.ImageFolder(root=train_dir, transform=transform)
    val_dataset = datasets.ImageFolder(root=val_dir, transform=transform)

    train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True)
    val_loader = DataLoader(val_dataset, batch_size=32, shuffle=False)

    print("✅ Data loaded.")
    model = SimpleCNN()
    print("✅ Model initialized.")

    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)
    print("✅ Optimizer and loss function ready.")

    print("🚀 Starting training...")
    for epoch in range(5):
        model.train()
        for batch_idx, (data, target) in enumerate(train_loader):
            optimizer.zero_grad()
            output = model(data)
            loss = criterion(output, target)
            loss.backward()
            optimizer.step()

            if batch_idx % 100 == 0:
                print(f"📦 Epoch [{epoch+1}/5], Step [{batch_idx}/{len(train_loader)}], Loss: {loss.item():.4f}")

    print("✅ Training finished.")
    save_model(model, "apps/ai/classifier/model.pt")
    print("📁 Model saved to disk.")

if __name__ == "__main__":
    train()

