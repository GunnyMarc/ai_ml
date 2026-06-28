# Facial Emotion Detection

A deep learning capstone project that classifies facial images into four emotions: **happy**, **sad**, **neutral**, and **surprise**. Built with TensorFlow/Keras and designed for Google Colab execution.

## Project Architecture

```
facial_emotion_detection/
├── notebook/
│   ├── maburacz_Facial_Emotion_Detection.ipynb          # Main student submission notebook
│   ├── Reference_Notebook_Facial_Emotion_Detection_Full_Code.ipynb
│   ├── Reference_Notebook_Facial_Emotion_Detection_Low_Code.ipynb
│   ├── model1.keras                  # Base CNN weights
│   ├── model2.keras                  # Complex CNN weights
│   ├── vggmodel.keras                # VGG16 transfer learning weights
│   ├── Resnetmodel.keras             # ResNet101 transfer learning weights
│   ├── Efficientnetmodel.keras       # EfficientNetV2B2 weights
│   ├── model3.keras                  # Custom 5-Block CNN weights
│   ├── model3_classweighted.keras    # 5-Block CNN with class weighting
│   ├── efficientnet_finetuned.keras  # Fine-tuned EfficientNetV2B2
│   └── emotion_detector.tflite       # Quantized TFLite model for deployment
├── data/
│   └── Facial_emotion_images/
│       ├── train/       # 15,109 images (4 classes)
│       ├── test/        # 128 images (32 per class)
│       └── validation/  # 4,977 images (generated via validation_split)
├── check_gpu_cell.py                 # GPU availability check utility
└── notebook_recommended_enhancements.md
```

## Dataset

| Split      | Images | Classes                          |
|------------|--------|----------------------------------|
| Train      | 15,109 | happy, sad, neutral, surprise    |
| Validation | 4,977  | happy, sad, neutral, surprise    |
| Test       | 128    | 32 per class                     |

- Image size: **48 x 48 pixels**
- Color modes: grayscale `(48,48,1)` for custom CNNs; RGB `(48,48,3)` for transfer learning models
- Data augmentation applied to training set: rotation, zoom, width/height shift, horizontal flip

## Models

The notebook implements and compares **6 model architectures** across two categories:

### Custom CNNs (grayscale input)

| # | Model | Architecture | Key Details |
|---|-------|-------------|-------------|
| 1 | **Base CNN** | 3 conv blocks | Conv2D(64/32/32) + MaxPool + Dropout, Dense(512) |
| 2 | **Complex CNN** | 4 conv blocks | Conv2D(256/128/64/32) + BatchNorm + LeakyReLU(0.1) |
| 3 | **Custom 5-Block CNN** | 5 conv blocks | Conv2D(64/128/512/512/128) + BatchNorm + Dropout, Dense(256/512) |

### Transfer Learning (RGB input, ImageNet weights)

| # | Model | Base Network | Strategy |
|---|-------|-------------|----------|
| 4 | **VGG16** | VGG16 (frozen) | Custom classification head |
| 5 | **ResNet101** | ResNet101 (frozen) | Custom classification head |
| 6 | **EfficientNetV2B2** | EfficientNetV2B2 | Frozen base + fine-tuned top 30% of layers |

All models use:
- **Loss**: `categorical_crossentropy`
- **Output**: `Dense(4, activation='softmax')`
- **Callbacks**: `ModelCheckpoint`, `EarlyStopping`, `ReduceLROnPlateau`

## Enhancements

Three enhancements are applied to improve performance:

1. **Class weighting** — `compute_class_weight('balanced')` from scikit-learn addresses training set imbalance
2. **Fine-tuning** — Top 30% of EfficientNetV2B2 layers unfrozen and retrained with a low learning rate (1e-4)
3. **TFLite conversion** — Dynamic range quantization produces `emotion_detector.tflite` (~4x size reduction) for edge/mobile deployment

## Results

The **Custom 5-Block CNN (Model 3)** achieved the best test accuracy at **84.38%**, outperforming all transfer learning models. This demonstrates that for small 48x48 grayscale facial images, purpose-built lightweight CNNs outperform frozen ImageNet-pretrained models whose features were learned on large natural images.

The best model is exported to TFLite format for real-time inference on mobile and edge devices.

## Tech Stack

- **Python 3** — Runtime
- **TensorFlow / Keras** — Model training and inference
- **NumPy / Pandas** — Data manipulation
- **Matplotlib / Seaborn** — Visualization
- **scikit-learn** — Class weight computation, metrics
- **Google Colab** — Execution environment (GPU)

## Getting Started

1. Upload the dataset ZIP to Google Drive (do **not** unzip manually)
2. Open `notebook/maburacz_Facial_Emotion_Detection.ipynb` in Google Colab
3. Mount Google Drive, then run all cells sequentially

To convert the notebook for submission:

```bash
jupyter nbconvert --to html notebook/maburacz_Facial_Emotion_Detection.ipynb
```

## License

Educational capstone project.
