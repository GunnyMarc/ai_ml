# Rubric Test 1 - Assessment of v2.0 Notebook

**File assessed:** `maburacz_High_code_SVHN_Digit_Recognition_v2.0_3Mar2026.ipynb`

---

## 1. Data Pre-Processing for ANNs (7 pts)

| Sub-criterion | Status | Evidence |
|---|---|---|
| Problem Definition - Business overview | PASS | Cell 1: Context section explains SVHN, Google Maps use case, and real-world application |
| Problem Definition - Data overview | PASS | Cell 1: Dataset section describes .h5 format, subset of 600K images. Cell 12: observation on 42K/18K split |
| Reshape training data for ANN | PASS | Cell 18: `X_train.reshape(..., 1024)` flattens 32x32 to 1D |
| Normalize data | PASS | Cell 18: `X_train / 255.0` |
| Reshape labels (one-hot) | PASS | Cell 22: `to_categorical(y_train)` |
| Print/verify shapes | PASS | Cell 20: prints training and test set shapes |
| Observation on preprocessing | PASS | Cell 23: detailed observation covering reshaping, normalization, and one-hot encoding |

**Verdict: SATISFIED**

---

## 2. Model Performance Summary - ANNs (15 pts)

| Sub-criterion | Status | Evidence |
|---|---|---|
| Build Model 1 per architecture | PASS | Cell 28: `nn_model_1()` matches spec (64-32-10, relu, softmax, Adam lr=0.001, 20 epochs) |
| Build Model 2 per architecture | PASS | Cell 37: `nn_model_2()` matches spec (256-128-D(0.2)-64-64-32-BN-10, Adam lr=0.0005, 30 epochs) |
| Observations for Model 1 | PASS | Cell 29: detailed observations on architecture, stagnation, potential causes. Cell 32: convergence, accuracy, overfitting analysis |
| Observations for Model 2 | PASS | Cell 40: improved accuracy, regularization effects, convergence, overfitting gap |
| Plot training/validation accuracy (Model 1) | PASS | Cell 31: plots accuracy and val_accuracy with title, labels, legend |
| Plot training/validation accuracy (Model 2) | PASS | Cell 39: plots accuracy and val_accuracy with title, labels, legend |
| Confusion matrix (ANN) | PASS | Cell 46: `confusion_matrix` + seaborn heatmap for ANN Model 2 |
| Classification report (ANN) | PASS | Cell 46: `classification_report(y_test, test_pred)` |
| Insights from confusion matrix | PASS | Cell 47: discusses per-class performance, misclassification patterns, digit-pair confusion, ANN limitations |

**Verdict: SATISFIED**

---

## 3. Data Pre-Processing for CNNs (8 pts)

| Sub-criterion | Status | Evidence |
|---|---|---|
| Reload dataset | PASS | Cell 50: fresh load from .h5 file |
| Reshape for CNN (4D) | PASS | Cell 57: `X_train.reshape(..., 32, 32, 1)` |
| Normalize | PASS | Cell 59: `X_train / 255.0` |
| One-hot encode labels | PASS | Cell 63: `to_categorical(y_train)` |
| Print/verify shapes | PASS | Cell 61: prints shapes |
| Observation on preprocessing | PASS | Cell 64: explains 4D tensor, spatial preservation, normalization, one-hot encoding |

**Verdict: SATISFIED**

---

## 4. Model Performance Summary - CNNs (15 pts)

| Sub-criterion | Status | Evidence |
|---|---|---|
| Build CNN Model 1 per architecture | PASS | Cell 69: matches spec (Conv16-LeakyReLU-Conv32-LeakyReLU-MaxPool-Flatten-Dense32-LeakyReLU-10, Adam lr=0.001, 20 epochs) |
| Build CNN Model 2 per architecture | PASS | Cell 77: matches spec (Conv16-LR-Conv32-LR-MP-BN-Conv32-LR-Conv64-LR-MP-BN-Flatten-Dense32-LR-D(0.5)-10, Adam lr=0.001, 30 epochs) |
| Observations for CNN Model 1 | PASS | Cell 72: spatial features, LeakyReLU, overfitting, MaxPooling, filter progression |
| Observations for CNN Model 2 | PASS | Cell 80: best performance, regularization, BatchNorm, deeper features, Dropout, convergence |
| Plot training/validation accuracy (CNN Model 1) | PASS | Cell 71: plots accuracy and val_accuracy |
| Plot training/validation accuracy (CNN Model 2) | PASS | Cell 79: plots accuracy and val_accuracy |
| Confusion matrix (CNN) | PASS | Cell 87: `confusion_matrix` + seaborn heatmap for CNN Model 2 |
| Classification report (CNN) | PASS | Cell 87: `classification_report(y_test_true, test_pred)` |
| Insights from confusion matrix | PASS | Cell 88: detailed digit-pair confusion patterns (3/5, 1/7, 9/4), diagonal dominance, per-class error analysis |

**Verdict: SATISFIED**

---

## 5. Choosing the Final Model (5 pts)

| Sub-criterion | Status | Evidence |
|---|---|---|
| State which model is chosen | PASS | Cell 88: "CNN Model 2 is selected as the final model" |
| Explain why | PASS | Cell 88: 5 numbered reasons (highest accuracy, regularization, hierarchical features, generalization, CNNs outperform ANNs on images) |
| Compare all models | PASS | Cell 88: comparison summary table of all 4 models with architectures and accuracy ranges |

**Verdict: SATISFIED**

---

## 6. Report - Overall quality / Notebook - Overall (10 pts)

| Sub-criterion | Status | Notes |
|---|---|---|
| Structure and flow | PASS | Clear progression: Context/Objective -> Data Loading -> ANN Preprocessing -> ANN Model 1 -> ANN Model 2 -> ANN Evaluation -> CNN Preprocessing -> CNN Model 1 -> CNN Model 2 -> CNN Evaluation -> Final Model Selection |
| Well commented code | MINOR GAP | Most code cells have comments (model definition cells have 12-23 comments each). However, **Cell 5** (library imports, 12 lines) and **Cell 3** (drive mount) have **zero comments**. Adding brief comments to the imports cell explaining the purpose of key libraries would strengthen this criterion. |
| Section headers and markdown | PASS | Consistent use of `##` and `###` headers, bold text, numbered lists, bullet points throughout |
| Observations quality | PASS | Every required observation section contains substantive technical analysis with multiple bullet points |

**Verdict: MOSTLY SATISFIED -- one minor gap in code comments on imports cell (Cell 5)**

---

## Overall Summary

| Criteria | Points | Status |
|---|---|---|
| Data Pre-Processing for ANNs | 7 | SATISFIED |
| Model Performance Summary - ANNs | 15 | SATISFIED |
| Data Pre-Processing for CNNs | 8 | SATISFIED |
| Model Performance Summary - CNNs | 15 | SATISFIED |
| Choosing the Final Model | 5 | SATISFIED |
| Report - Overall quality / Notebook | 10 | MOSTLY SATISFIED (minor gap: uncommented imports cell) |
| **Total** | **60** | |

### Gap identified:
- **Cell 5 (library imports):** 12 lines of imports with zero comments. For a "well commented code" criterion, adding brief comments explaining the purpose of each import group is recommended.
