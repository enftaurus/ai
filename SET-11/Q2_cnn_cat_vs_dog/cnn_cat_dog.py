import os
import sys
import torch
import torch.nn as nn
import matplotlib.pyplot as plt
from PIL import Image
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

# Dataset: Oxford-IIIT Pet (37 cat/dog breeds, ~7,400 images). torchvision downloads it
# (~800 MB) into ./data on the first run; target_types="binary-category" gives 0 = cat, 1 = dog.
CLASSES = ["cat", "dog"]
MODEL_PATH = "cat_dog_cnn.pth"
IMG_SIZE, EPOCHS, BATCH = 128, 8, 32
device = "cuda" if torch.cuda.is_available() else "cpu"

train_tf = transforms.Compose([
    transforms.Resize((IMG_SIZE, IMG_SIZE)),
    transforms.RandomHorizontalFlip(),
    transforms.RandomRotation(10),
    transforms.ToTensor(),
    transforms.Normalize([0.5] * 3, [0.5] * 3),
])
test_tf = transforms.Compose([
    transforms.Resize((IMG_SIZE, IMG_SIZE)),
    transforms.ToTensor(),
    transforms.Normalize([0.5] * 3, [0.5] * 3),
])

class CNN(nn.Module):
    def __init__(self):
        super().__init__()
        def block(i, o):
            return nn.Sequential(nn.Conv2d(i, o, 3, padding=1), nn.BatchNorm2d(o), nn.ReLU(), nn.MaxPool2d(2))
        self.features = nn.Sequential(block(3, 32), block(32, 64), block(64, 128), block(128, 256))
        self.classifier = nn.Sequential(
            nn.AdaptiveAvgPool2d(1), nn.Flatten(), nn.Dropout(0.3), nn.Linear(256, 2))

    def forward(self, x):
        return self.classifier(self.features(x))

def run_epoch(model, loader, loss_fn, opt=None):
    model.train(opt is not None)
    total_loss, correct, n = 0.0, 0, 0
    with torch.set_grad_enabled(opt is not None):
        for x, y in loader:
            x, y = x.to(device), y.to(device)
            out = model(x)
            loss = loss_fn(out, y)
            if opt:
                opt.zero_grad()
                loss.backward()
                opt.step()
            total_loss += loss.item() * len(y)
            correct += (out.argmax(1) == y).sum().item()
            n += len(y)
    return total_loss / n, correct / n

def train(train_set, test_set):
    train_dl = DataLoader(train_set, batch_size=BATCH, shuffle=True, num_workers=2)
    test_dl = DataLoader(test_set, batch_size=BATCH, num_workers=2)
    model = CNN().to(device)
    loss_fn = nn.CrossEntropyLoss()
    opt = torch.optim.Adam(model.parameters(), lr=1e-3)
    hist = {"train_loss": [], "test_loss": [], "train_acc": [], "test_acc": []}
    print(f"Training on {len(train_set)} images, testing on {len(test_set)} images ({device})")
    for epoch in range(1, EPOCHS + 1):
        tl, ta = run_epoch(model, train_dl, loss_fn, opt)
        vl, va = run_epoch(model, test_dl, loss_fn)
        for k, v in zip(hist, (tl, vl, ta, va)):
            hist[k].append(v)
        print(f"Epoch {epoch}/{EPOCHS}: train loss {tl:.4f} acc {ta:.3f} | test loss {vl:.4f} acc {va:.3f}")
    torch.save(model.state_dict(), MODEL_PATH)
    print("Model saved as", MODEL_PATH)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
    ax1.plot(hist["train_loss"], label="train"); ax1.plot(hist["test_loss"], label="test")
    ax1.set_title("Loss"); ax1.set_xlabel("Epoch"); ax1.legend()
    ax2.plot(hist["train_acc"], label="train"); ax2.plot(hist["test_acc"], label="test")
    ax2.set_title("Accuracy"); ax2.set_xlabel("Epoch"); ax2.legend()
    plt.tight_layout()
    plt.savefig("training_curves.png")
    print("Training curves saved as training_curves.png")
    return model

def predict(model, path):
    img = Image.open(path).convert("RGB")
    model.eval()
    with torch.no_grad():
        probs = torch.softmax(model(test_tf(img).unsqueeze(0).to(device)), 1)[0]
    label = CLASSES[probs.argmax().item()]
    print(f"{path}: {label.upper()}  (cat {probs[0]:.2%}, dog {probs[1]:.2%})")
    plt.figure()
    plt.imshow(img)
    plt.title(f"Prediction: {label} ({probs.max():.1%})")
    plt.axis("off")
    plt.savefig("prediction.png")
    plt.show()

if __name__ == "__main__":
    if os.path.exists(MODEL_PATH):
        model = CNN().to(device)
        model.load_state_dict(torch.load(MODEL_PATH, map_location=device))
        print("Loaded trained model from", MODEL_PATH)
    else:
        train_set = datasets.OxfordIIITPet("data", split="trainval", target_types="binary-category",
                                           transform=train_tf, download=True)
        test_set = datasets.OxfordIIITPet("data", split="test", target_types="binary-category",
                                          transform=test_tf, download=True)
        model = train(train_set, test_set)

    path = sys.argv[1] if len(sys.argv) > 1 else input("Enter path of an image to classify: ").strip().strip('"')
    predict(model, path)
