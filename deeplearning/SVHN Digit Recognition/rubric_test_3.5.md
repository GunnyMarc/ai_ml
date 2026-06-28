# Rubric Test 3.5 - Assessment of v3.5 Notebook

**File assessed:** `maburacz_High_code_SVHN_Digit_Recognition_v3.5_3Mar2026.ipynb`

**Change from v2.0:** Added descriptive comments to Cell 5 (library imports), grouping imports by purpose (data manipulation, visualization, scikit-learn utilities, deep learning framework, Keras building blocks, loss/optimizer, and one-hot encoding utility).

---

## 1. Data Pre-Processing for ANNs (7 pts)

| Sub-criterion | Status | Evidence |
|---|---|---|
| Problem Definition - Business overview | PASS | Cell 1: Context section explains SVHN dataset, Google Maps use case for transcribing address numbers, and real-world application of deep learning for object recognition in natural scenes |
| Problem Definition - Data overview | PASS | Cell 1: Dataset section describes .h5 format, subset of original 600K+ images. Cell 12: observation on 42K train / 18K test split with analysis of class distribution and data provenance |
| Reshape training data for ANN | PASS | Cell 18: `X_train.reshape(X_train.shape[0], 1024)` flattens 32x32 images to 1D vectors |
| Normalize data | PASS | Cell 18: `X_train / 255.0` scales pixel values from [0-255] to [0-1] |
| Reshape labels (one-hot encode) | PASS | Cell 22: `to_categorical(y_train)` converts integer labels to one-hot vectors of length 10 |
| Print/verify shapes | PASS | Cell 20: prints training set shape (42000, 1024) and test set shape (18000, 1024) |
| Observation on preprocessing | PASS | Cell 23: comprehensive observation covering reshaping, normalization rationale, one-hot encoding mathematics, and feature dimensionality analysis |

**Verdict: FULLY SATISFIED (7/7)**

---

## 2. Model Performance Summary - ANNs (15 pts)

| Sub-criterion | Status | Evidence |
|---|---|---|
| Build Model 1 per given architecture | PASS | Cell 28: `nn_model_1()` implements Input(1024) -> Dense(64, relu) -> Dense(32, relu) -> Dense(10, softmax), compiled with categorical_crossentropy, Adam(lr=0.001), trained for 20 epochs, batch_size=128, validation_split=0.2 |
| Build Model 2 per given architecture | PASS | Cell 37: `nn_model_2()` implements Dense(256, relu) -> Dense(128, relu) -> Dropout(0.2) -> Dense(64, relu) -> Dense(64, relu) -> Dense(32, relu) -> BatchNormalization -> Dense(10, softmax), compiled with Adam(lr=0.0005), trained for 30 epochs |
| Valuable observations (Model 1) | PASS | Cell 29: detailed analysis of architecture, parameter count (68,010), accuracy stagnation at ~9.95%, loss plateau at ~2.3027, gradient flow analysis, He initialization suggestion. Cell 32: convergence behavior, bias-variance tradeoff, loss landscape interpretation, validation curve stability |
| Valuable observations (Model 2) | PASS | Cell 40: improved accuracy analysis, regularization effects of Dropout and BatchNorm, convergence comparison, parameter count analysis (~300K+), Dropout placement strategy, growing train-val gap diagnosis, ANN ceiling discussion |
| Plot training/validation accuracy (Model 1) | PASS | Cell 31: matplotlib plot with training accuracy (dashed), validation accuracy (dashed), axis labels, title "ANN Model 1", legend |
| Plot training/validation accuracy (Model 2) | PASS | Cell 39: matplotlib plot with training accuracy, validation accuracy, axis labels, title "ANN Model 2", legend |
| Confusion matrix plotted | PASS | Cell 46: seaborn heatmap of `confusion_matrix(y_test, test_pred)` with annotations, axis labels (Actual/Predicted), title "ANN Model 2 - Confusion Matrix" |
| Classification report printed | PASS | Cell 46: `print(classification_report(y_test, test_pred))` showing precision, recall, F1-score per class |
| Insights from confusion matrix | PASS | Cell 47: discusses per-class performance, digit-pair confusion patterns (3/8, 5/6), precision vs. recall tradeoffs, weighted vs. macro averages, confusion matrix asymmetries, computational efficiency, and transition rationale to CNNs |

**Verdict: FULLY SATISFIED (15/15)**

---

## 3. Data Pre-Processing for CNNs (8 pts)

| Sub-criterion | Status | Evidence |
|---|---|---|
| Reload dataset | PASS | Cell 50: fresh load from .h5 file to obtain unmodified pixel values |
| Reshape for CNN (4D tensor) | PASS | Cell 57: `X_train.reshape(X_train.shape[0], 32, 32, 1)` creates (samples, height, width, channels) format |
| Normalize data | PASS | Cell 59: `X_train / 255.0` |
| One-hot encode labels | PASS | Cell 63: `to_categorical(y_train)` |
| Print/verify shapes | PASS | Cell 61: prints training set shape (42000, 32, 32, 1) and test set shape (18000, 32, 32, 1) |
| Observation on preprocessing | PASS | Cell 64: explains 4D tensor requirement, spatial adjacency preservation, channels-last (NHWC) memory layout, contrast with ANN flattening approach |

**Verdict: FULLY SATISFIED (8/8)**

---

## 4. Model Performance Summary - CNNs (15 pts)

| Sub-criterion | Status | Evidence |
|---|---|---|
| Build CNN Model 1 per given architecture | PASS | Cell 69: `cnn_model_1()` implements Conv2D(16, 3x3, same) -> LeakyReLU(0.1) -> Conv2D(32, 3x3, same) -> LeakyReLU(0.1) -> MaxPooling2D(2x2) -> Flatten -> Dense(32) -> LeakyReLU(0.1) -> Dense(10, softmax), compiled with Adam(lr=0.001), trained for 20 epochs, batch_size=32 |
| Build CNN Model 2 per given architecture | PASS | Cell 77: `cnn_model_2()` implements Conv2D(16) -> LR -> Conv2D(32) -> LR -> MaxPool -> BN -> Conv2D(32) -> LR -> Conv2D(64) -> LR -> MaxPool -> BN -> Flatten -> Dense(32) -> LR -> Dropout(0.5) -> Dense(10, softmax), compiled with Adam(lr=0.001), trained for 30 epochs, batch_size=128 |
| Valuable observations (CNN Model 1) | PASS | Cell 72: ANN-to-CNN improvement quantified, spatial feature learning, LeakyReLU rationale, overfitting tendency, MaxPooling effectiveness, receptive field analysis (5x5), filter progression (16->32), Flatten bottleneck (256:1 compression), batch size impact |
| Valuable observations (CNN Model 2) | PASS | Cell 80: best model performance, effective regularization, BatchNorm placement rationale, two-block design, Dropout ensemble effect (2^32 sub-networks), feature map dimension analysis, convergence behavior, recommendations for further improvement |
| Plot training/validation accuracy (CNN Model 1) | PASS | Cell 71: matplotlib plot with training/validation accuracy, axis labels, title "CNN Model 1", legend |
| Plot training/validation accuracy (CNN Model 2) | PASS | Cell 79: matplotlib plot with training/validation accuracy, axis labels, title "CNN Model 2", legend |
| Confusion matrix plotted | PASS | Cell 87: seaborn heatmap of `confusion_matrix(y_test_true, test_pred)` with annotations, axis labels, title "CNN Model 2 - Confusion Matrix" |
| Classification report printed | PASS | Cell 87: `print(classification_report(y_test_true, test_pred))` |
| Insights from confusion matrix | PASS | Cell 88: detailed digit-pair confusion patterns (3/5, 1/7, 9/4), diagonal dominance analysis, per-class error analysis grouped by performance tier (high/moderate/low), SVHN vs. MNIST comparison |

**Verdict: FULLY SATISFIED (15/15)**

---

## 5. Choosing the Final Model (5 pts)

| Sub-criterion | Status | Evidence |
|---|---|---|
| State which model is chosen | PASS | Cell 88: "CNN Model 2 is selected as the final model" |
| Explain why (with reasoning) | PASS | Cell 88: 5 numbered reasons -- (1) highest test accuracy ~90%, (2) BatchNormalization + Dropout provide effective regularization, (3) deeper convolutional architecture enables hierarchical feature extraction, (4) good generalization with aligned train/val accuracy, (5) CNNs fundamentally outperform ANNs on image tasks by preserving spatial relationships |
| Compare across all models | PASS | Cell 88: model comparison summary listing all 4 models with shorthand architectures and accuracy ranges, plus a regularization strategy comparison table |

**Verdict: FULLY SATISFIED (5/5)**

---

## 6. Report - Overall quality / Notebook - Overall (10 pts)

| Sub-criterion | Status | Evidence |
|---|---|---|
| Structure and flow | PASS | Clear logical progression: Context/Objective/Dataset -> Mount/Imports -> Data Loading -> Visualization -> ANN Preprocessing -> ANN Model 1 (build, train, observe, plot) -> ANN Model 2 (build, train, observe, plot) -> ANN Evaluation (predict, report, confusion matrix, insights) -> CNN section mirrors same structure -> Final Model Selection with comprehensive comparison |
| Well commented code | PASS | 34 of 35 code cells contain descriptive comments. The only uncommented cell is Cell 3 (2-line Google Drive mount: `from google.colab import drive` / `drive.mount(...)`) which is trivially self-explanatory. Model definition cells (Cells 28, 37, 69, 77) are thoroughly commented with 12-23 comments each, describing every layer's purpose. Cell 5 (library imports) now includes 7 comment groups explaining the purpose of each import category. |
| Section headers and markdown | PASS | Consistent hierarchy of `#`, `##`, and `###` headers. Bold text for emphasis. Numbered and bulleted lists. Markdown tables in final observations. Clear separation between instructional prompts and student responses. |
| Observations quality | PASS | All observation sections contain substantive, multi-bullet technical analysis. Observations progress from descriptive (what happened) to analytical (why it happened) to prescriptive (what to do next). Final observations include a regularization comparison table, per-class error analysis, and 6 specific recommendations for further improvement. |

**Verdict: FULLY SATISFIED (10/10)**

---

## Overall Summary

| # | Criteria | Points | Status |
|---|---|---|---|
| 1 | Data Pre-Processing for ANNs | 7 | FULLY SATISFIED |
| 2 | Model Performance Summary - ANNs | 15 | FULLY SATISFIED |
| 3 | Data Pre-Processing for CNNs | 8 | FULLY SATISFIED |
| 4 | Model Performance Summary - CNNs | 15 | FULLY SATISFIED |
| 5 | Choosing the Final Model | 5 | FULLY SATISFIED |
| 6 | Report - Overall quality / Notebook | 10 | FULLY SATISFIED |
| | **Total** | **60** | **ALL CRITERIA MET** |

### Change from v2.0 -> v3.5:
- **Fixed:** Cell 5 (library imports) now contains 7 descriptive comment groups covering data manipulation, visualization, scikit-learn utilities, deep learning framework, Keras model building blocks, loss/optimizer, and one-hot encoding utility.
- **Result:** The "well commented code" sub-criterion under Criteria 6 now fully passes with 34/35 code cells commented (the sole exception being the trivial 2-line drive mount cell).

### No remaining gaps identified.
