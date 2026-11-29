import torch
from torchvision import datasets, transforms
from torch.utils.data import DataLoader
from apps.ai.classifier.classifier_model import SimpleCNN

def get_data_loaders(batch_size=32):
    transform = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize((0.5,), (0.5,))
    ])

    train_dataset = datasets.MNIST(root='./data', train=True, download=True, transform=transform)
    test_dataset = datasets.MNIST(root='./data', train=False, download=True, transform=transform)

    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
    test_loader = DataLoader(test_dataset, batch_size=batch_size)

    return train_loader, test_loader

def save_model(model, path="apps/ai/classifier/model.pt"):
    torch.save(model.state_dict(), path)

def load_model(path="apps/ai/classifier/model.pt"):
    model = SimpleCNN()
    model.load_state_dict(torch.load(path, map_location=torch.device('cpu')))
    model.eval()
    return model

def predict(model, image_tensor):
    with torch.no_grad():
        outputs = model(image_tensor.unsqueeze(0))  # add batch dimension
        _, predicted = torch.max(outputs, 1)
        return predicted.item()