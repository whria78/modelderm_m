# Model Dermatology REST API

**License:** This API is free to use for any purpose, including commercial use. No restrictions apply.

> **Important:** The API expects a square (`256x256`) image. The provided `modelderm()` function center-crops and resizes input images before sending them to the server.

---

## TEST = Edinburgh Dataset

| Model | Top-1 (%) | Top-3 (%) | Top-5 (%) | Malignancy (AUC) |
| :--- | :---: | :---: | :---: | :---: |
| Build2018 (JID 2020) | 57.2 | 81.8 | 88.7 | 0.939 |
| Build2019 (JAMA Dermatology 2019) | 54.5 | 79.6 | 86.4 | 0.946 |
| Build2020 (Plos Medicine 2020) | 58.9 | 82.0 | 89.3 | 0.952 |
| **Build2022 Flash** | **59.4** | **81.6** | **88.7** | **0.942** |
| Build2024 (npj Digital Medicine 2025) | 67.5 | 86.8 | 91.8 | 0.961 |
| Build2025 (JAMA Dermatology 2026) | 72.4 | 90.2 | 94.2 | 0.967 |

*Note: This API uses an INT8 quantization-aware trained (QAT) version of the Build2022 Flash model.*
---

## Usage

```python
import cv2
from test import modelderm, format_topdx

server_url = "https://t.modelderm.com/api_m"
api_key = "test"

# 1) Local file path
res = modelderm(server_url, api_key, "./testimgs/1.jpg").decode("unicode_escape")
print(format_topdx(res))

# 2) OpenCV / NumPy array
img = cv2.imread("./testimgs/1.jpg", cv2.IMREAD_COLOR | cv2.IMREAD_IGNORE_ORIENTATION)
res = modelderm(server_url, api_key, img, filename="1.jpg").decode("unicode_escape")
print(format_topdx(res))
```

---

## Console Output

```text
### 5 files found in ./testimgs.

--- [Example 1] Calling with file path ---
Processing (1/5) : ./testimgs/1.jpg
  Top 1: Melanocytic nevus - 68.3%
  Top 2: Dysplastic nevus - 15.3%
  Top 3: Melanonychia - 9.3%
  Top 4: Nonspecific (normal) - 3.1%
  Top 5: Scar - 1.7%
Processing (2/5) : ./testimgs/3.jpg
  Top 1: Melanocytic nevus - 99.3%
  Top 2: Dysplastic nevus - 0.5%
  Top 3: Lentigo - 0.1%
  Top 4: Dermatofibroma - 0.0%
  Top 5: Congenital nevus - 0.0%
Processing (3/5) : ./testimgs/5.jpg
  Top 1: Dysplastic nevus - 43.0%
  Top 2: Melanocytic nevus - 27.0%
  Top 3: Malignant melanoma - 25.7%
  Top 4: Seborrheic keratosis - 2.2%
  Top 5: Congenital nevus - 1.8%
Processing (4/5) : ./testimgs/2.jpg
  Top 1: Melanocytic nevus - 97.9%
  Top 2: Dysplastic nevus - 0.9%
  Top 3: Lentigo - 0.4%
  Top 4: Congenital nevus - 0.3%
  Top 5: Halo nevus - 0.1%
Processing (5/5) : ./testimgs/4.jpg
  Top 1: Hemangioma - 81.6%
  Top 2: Cherry Hemangioma - 18.0%
  Top 3: Pyogenic granuloma - 0.3%
  Top 4: Dermatofibroma - 0.0%
  Top 5: Wart - 0.0%

--- [Example 2] Calling with OpenCV (NumPy) array ---
Processing (1/5) : ./testimgs/1.jpg
  Top 1: Melanocytic nevus - 68.3%
  Top 2: Dysplastic nevus - 15.3%
  Top 3: Melanonychia - 9.3%
  Top 4: Nonspecific (normal) - 3.1%
  Top 5: Scar - 1.7%
Processing (2/5) : ./testimgs/3.jpg
  Top 1: Melanocytic nevus - 99.3%
  Top 2: Dysplastic nevus - 0.5%
  Top 3: Lentigo - 0.1%
  Top 4: Dermatofibroma - 0.0%
  Top 5: Congenital nevus - 0.0%
Processing (3/5) : ./testimgs/5.jpg
  Top 1: Dysplastic nevus - 43.0%
  Top 2: Melanocytic nevus - 27.0%
  Top 3: Malignant melanoma - 25.7%
  Top 4: Seborrheic keratosis - 2.2%
  Top 5: Congenital nevus - 1.8%
Processing (4/5) : ./testimgs/2.jpg
  Top 1: Melanocytic nevus - 97.9%
  Top 2: Dysplastic nevus - 0.9%
  Top 3: Lentigo - 0.4%
  Top 4: Congenital nevus - 0.3%
  Top 5: Halo nevus - 0.1%
Processing (5/5) : ./testimgs/4.jpg
  Top 1: Hemangioma - 81.6%
  Top 2: Cherry Hemangioma - 18.0%
  Top 3: Pyogenic granuloma - 0.3%
  Top 4: Dermatofibroma - 0.0%
  Top 5: Wart - 0.0%

FINISHED
```