# CNN Image Classification: Cat or Dog (PyTorch)

## Aim
Build a Convolutional Neural Network that identifies whether an uploaded image contains a cat or a dog.

## Dataset
**Oxford-IIIT Pet** (37 cat and dog breeds, about 7,400 images), downloaded automatically by `torchvision` into `data/` on the first run (~800 MB).
`target_types="binary-category"` gives the label 0 = cat, 1 = dog.
- `trainval` split → training (~3,680 images)
- `test` split → testing (~3,670 images)

## Theory
A CNN learns image features itself:
- **Convolution**: small filters slide over the image and detect edges, textures, then shapes (ears, eyes)
- **ReLU**: non-linearity
- **Max pooling**: halves the image size, keeps the strongest features
- **Fully connected layer**: turns the features into class scores; softmax turns scores into probabilities

## Model
```
Input 3×128×128
→ [Conv 3×3 → BatchNorm → ReLU → MaxPool] × 4   (32, 64, 128, 256 filters)
→ Global average pool → Dropout(0.3) → Linear(256 → 2)
```
Loss: cross-entropy. Optimizer: Adam (lr 0.001). 8 epochs, batch size 32. Random flips/rotations are used for augmentation.

## How to run
```
pip install torch torchvision matplotlib pillow
python cnn_cat_dog.py                 (asks for an image path)
python cnn_cat_dog.py my_cat.jpg      (or pass it directly)
```
- **First run**: downloads the dataset, trains, saves `cat_dog_cnn.pth` and `training_curves.png`, then classifies your image
- **Later runs**: loads `cat_dog_cnn.pth` and classifies straight away (delete the file to retrain)

Training takes a few minutes on a GPU and roughly 30–60 minutes on a laptop CPU.

## Output
```
Training on 3680 images, testing on 3669 images (cpu)
Epoch 1/8: train loss ... acc ... | test loss ... acc ...
...
Model saved as cat_dog_cnn.pth
my_cat.jpg: CAT  (cat 9x.xx%, dog x.xx%)
```
The prediction is also shown on the image and saved as `prediction.png`.
