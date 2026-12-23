# Model Dermatology REST API

**License & Privacy:** This API is **free** to use for any purpose, including commercial use. For statistical purposes, request metadata and prediction results may be stored, **but submitted images are never stored on the server**.

## Endpoints

| Endpoint | Model | Input Image | Notes |
| :--- | :--- | :--- | :--- |
| `/api_m` | **Build2022 Flash** | Square (`256x256`) | INT8 QAT model (CNN classification) |
| `/api_m2` | **Build2025** | Square (max `1500x1500`) | CNN + R-CNN lesion detection. **Per-IP rate limits apply due to limited GPU resources.** |

> **Important:** The provided `modelderm()` function automatically center-crops input images (resizing to `256x256` for `/api_m`, or downscaling to at most `1500x1500` for `/api_m2`) before sending them to the server.

---

## TEST = Edinburgh Dataset

| Model | Top-1 (%) | Top-3 (%) | Top-5 (%) | Malignancy (AUC) |
| :--- | :---: | :---: | :---: | :---: |
| Build2018 (JID 2020) | 57.2 | 81.8 | 88.7 | 0.939 |
| Build2019 (JAMA Dermatology 2019) | 54.5 | 79.6 | 86.4 | 0.946 |
| Build2020 (Plos Medicine 2020) | 58.9 | 82.0 | 89.3 | 0.952 |
| **Build2022 Flash (`/api_m`)** | **59.4** | **81.6** | **88.7** | **0.942** |
| Build2024 (npj Digital Medicine 2025) | 67.5 | 86.8 | 91.8 | 0.961 |
| **Build2025 (`/api_m2`)** | **72.4** | **90.2** | **94.2** | **0.967** |

*Note: `/api_m` serves an INT8 quantization-aware trained (QAT) version of the Build2022 Flash model. `/api_m2` serves the Build2025 model and is subject to per-IP usage limits due to GPU resource constraints.*

---

## test.py

```text
### Found 1 image(s) in ./testimgs

--- [Example 1] /api_m ([https://app.whria.net/api_m](https://app.whria.net/api_m)) ---
(1/1) ./testimgs/1.jpg
  [CNN] malignancy: 18.1%, fine: 100.0%
    Top 1: Melanocytic nevus - 68.3%
    Top 2: Dysplastic nevus - 15.3%
    Top 3: Melanonychia - 9.3%
    Top 4: Nonspecific (normal) - 3.1%
    Top 5: Scar - 1.7%

--- [Example 2] /api_m2 ([https://app.whria.net/api_m2](https://app.whria.net/api_m2)) ---
(1/1) ./testimgs/1.jpg
  [CNN] malignancy: 4.4%, fine: 99.0%
    Top 1: Melanocytic nevus - 85.0%
    Top 2: Dysplastic nevus - 10.8%
    Top 3: Nonspecific (normal) - 1.1%
    Top 4: Seborrheic keratosis - 0.7%
    Top 5: Mucosal melanotic macule - 0.6%
  [RCNN #1] bbox=(25.3, 15.3, 212.8, 202.8), malignancy: 5.5%, fine: 99.0%
    Top 1: Melanocytic nevus - 72.8%
    Top 2: Dysplastic nevus - 15.5%
    Top 3: Seborrheic keratosis - 4.3%
    Top 4: Nonspecific (normal) - 1.6%
    Top 5: Lentigo - 1.2%

FINISHED
```

---

## References

1. Augment Intelligence Dermatology : Deep Neural Networks Empower Medical Professionals in Diagnosing Skin Cancer and Predicting Treatment Options for 134 Skin Disorders. *J Invest Dermatol.* 2020
2. Keratinocytic Skin Cancer Detection on the Face using Region-based Convolutional Neural Network. *JAMA Dermatol.* 2019
3. Assessment of Deep Neural Networks for the Diagnosis of Benign and Malignant Skin Neoplasms in Comparison with Dermatologists: A Retrospective Validation Study. *PLOS Medicine*, 2020
4. Planet-wide Performance of a Skin Disease AI Algorithm Validated in Korea. *npj Digital Medicine* 2025