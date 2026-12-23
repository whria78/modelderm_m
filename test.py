###
### Model Dermatology REST API Example (/api_m & /api_m2)
### Han Seung Seog (whria78@snu.ac.kr)
###

import os
import sys
from urllib.parse import quote, urlparse

import cv2
import numpy as np
import requests


### Configuration ###
BASE_URL = "https://app.whria.net"
API_KEY = "test"  # Enter your API key


# Mapping from dx_code to English diagnosis name
DX_MAP = {
    "abnom": "ABNOM",
    "abscess": "Abscess",
    "acanthosisnigricans": "Acanthosis nigricans",
    "acne": "Acne",
    "acnescar": "Acne scar",
    "actinickeratosis": "Actinic keratosis",
    "acutegeneralizedexanthematouspustulosis": "Acute generalized exanthematous pustulosis",
    "alopeciaareata": "Alopecia areata",
    "amyloidosis": "Amyloidosis",
    "androgenicalopecia": "Androgenic alopecia",
    "anetoderma": "Anetoderma",
    "angioedema": "Angioedema",
    "angiofibroma": "Angiofibroma",
    "angiokeratoma": "Angiokeratoma",
    "angularcheilitis": "Angular cheilitis",
    "atopicdermatitis": "Atopic dermatitis",
    "basalcellcarcinoma": "Basal cell carcinoma",
    "beckernevus": "Becker nevus",
    "bluenevus": "Blue nevus",
    "bowendisease": "Intraepithelial carcinoma (Bowen disease)",
    "bullousdisease": "Bullous pemphigoid",
    "burn": "Burn",
    "cafeaulaitmacule": "Cafe au lait macule",
    "callus": "Callus",
    "cellulitis": "Cellulitis",
    "cheilitis": "Cheilitis",
    "cherryhemangioma": "Cherry Hemangioma",
    "chroniceczema": "Chronic eczema",
    "condyloma": "Condyloma",
    "confluentreticulatedpapillomatosis": "Confluent reticulated papillomatosis",
    "congenitalnevus": "Congenital nevus",
    "contactdermatitis": "Contact dermatitis",
    "cutaneoushorn": "Cutaneous horn",
    "cyst": "Cyst",
    "depressedscar": "Depressed scar",
    "dermalmelanosis": "Dermal melanosis",
    "dermatofibroma": "Dermatofibroma",
    "dilatedpore": "Dilated pore",
    "drugeruption": "Drug eruption",
    "dysplasticnevus": "Dysplastic nevus",
    "eccrinehidrocystoma": "Eccrine hidrocystoma",
    "eczemaherpeticum": "Eczema herpeticum",
    "epidermalcyst": "Epidermal cyst",
    "epidermalnevus": "Epidermal nevus",
    "erosionlaceration": "Erosion/Laceration",
    "erythemaabigne": "Erythema ab igne",
    "erythemaannularecentrifugum": "Erythema annulare centrifugum",
    "erythemamultiforme": "Erythema multiforme",
    "erythemanodosum": "Erythema nodosum",
    "exfoliativedermatitis": "Exfoliative dermatitis",
    "fifthdisease": "Fifth disease",
    "folliculitis": "Folliculitis",
    "folliculitisdecalvans": "Folliculitis decalvans",
    "fordycespot": "Fordyce spot",
    "freckle": "Freckle",
    "furuncle": "Furuncle",
    "granulomaannulare": "Granuloma annulare",
    "groverdisease": "Grover disease",
    "guttatepsoriasis": "Guttate psoriasis",
    "halonevus": "Halo nevus",
    "handeczema": "Hand eczema",
    "hemangioma": "Hemangioma",
    "hematoma": "Hematoma",
    "herpessimplex": "Herpes simplex",
    "herpeszoster": "Herpes zoster",
    "herpeticwhitlow": "Herpetic whitlow",
    "hidradenitissuppurativa": "Hidradenitis suppurativa",
    "hypertrophicscar": "Hypertrophic scar",
    "idiopathicguttatehypomelanosis": "Idiopathic guttate hypomelanosis",
    "impetigo": "Impetigo",
    "infantileeczema": "Infantile eczema",
    "inflammedcyst": "Inflammed cyst",
    "ingrowingnail": "Ingrowing nail",
    "insectbite": "Insect bite",
    "intertrigo": "Intertrigo",
    "irritatedlentigosebk": "Irritated lentigo or seborrheic keratosis",
    "irritatefibroma": "Irritate fibroma",
    "juvenilexanthogranuloma": "Juvenile xanthogranuloma",
    "keloid": "Keloid",
    "keratoacanthoma": "Keratoacanthoma",
    "keratoderma": "Keratoderma",
    "keratosispilaris": "Keratosis pilaris",
    "lentigo": "Lentigo",
    "lichennitidus": "Lichen nitidus",
    "lichenplanus": "Lichen planus",
    "lichensimplexchronicus": "Lichen simplex chronicus",
    "lichenstriatus": "Lichen striatus",
    "livedoidvasculitis": "Livedoid vasculitis",
    "livedoreticularis": "Livedo reticularis",
    "lupuserythematosus": "Lupus erythematosus",
    "lymphangioma": "Lymphangioma",
    "malignantmelanoma": "Malignant melanoma",
    "melanocyticnevus": "Melanocytic nevus",
    "melanonychia": "Melanonychia",
    "melasma": "Melasma",
    "milia": "Milia",
    "molluscumcontagiosum": "Molluscum contagiosum",
    "morphea": "Morphea",
    "mucocele": "Mucocele",
    "mucosalmelanoticmacule": "Mucosal melanotic macule",
    "mucouscyst": "Mucous cyst",
    "naildystrophy": "Nail dystrophy",
    "neurofibroma": "Neurofibroma",
    "neurofibromatosis": "Neurofibromatosis",
    "nevusdepigmentosus": "Nevus depigmentosus",
    "nevusspilus": "Nevus spilus",
    "nippleeczema": "Nipple eczema",
    "nonspecific": "Nonspecific (normal)",
    "normalnail": "Normal nail",
    "nummulareczema": "Nummular eczema",
    "onycholysis": "Onycholysis",
    "onychomycosis": "Onychomysosis",
    "organoidnevus": "Orgarnoid nevus",
    "otanevus": "Ota nevus",
    "palmoplantarpustulosis": "Palmoplantar pustulosis",
    "panniculitis": "Panniculitis",
    "papularurticaria": "Papular urticaria",
    "parapsoriasis": "Parapsoriasis",
    "paronychia": "Paronychia",
    "perioraldermatitis": "Perioral dermatitis",
    "periungualfibroma": "Periungual fibroma",
    "photosensitivedermatitis": "Photosensitive dermatitis",
    "pigmentedprogressivepurpuricdermatosis": "Pigmented progressive purpuric dermatosis",
    "pittedkeratolysis": "Pitted keratolysis",
    "pityriasisalba": "Pityriasis alba",
    "pityriasisamiantacea": "Pityriasis amiantacea",
    "pityriasislichenoideschronica": "Pityriasis lichenoides chronica",
    "pityriasislichenoidesetvarioliformisacuta": "Pityriasis lichenoides et varioliformis acuta",
    "pityriasisrosea": "Pityriasis rosea",
    "poikiloderma": "Poikiloderma",
    "pompholyx": "Pompholyx",
    "porokeratosis": "Porokeratosis",
    "poroma": "Poroma",
    "portwinestain": "Portwine stain",
    "postinflammatoryhyperpigmentation": "Postinflammatory hyperpigmentation",
    "prurigonodularis": "Prurigo nodularis",
    "prurigopigmentosa": "Prurigo pigmentosa",
    "psoriasis": "Psoriasis",
    "purpura": "Purpura",
    "pustularpsoriasis": "Pustular psoriasis",
    "pyodermagangrenosum": "Pyoderma gangrenosum",
    "pyogenicgranuloma": "Pyogenic granuloma",
    "rhielmelanosis": "Riehl melanosis",
    "rosacea": "Rosacea",
    "scabies": "Scabies",
    "scar": "Scar",
    "sebaceoushyperplasia": "Sebaceus hyperplasia",
    "seborrheicdermatitis": "Seborrheic dermatitis",
    "seborrheickeratosis": "Seborrheic keratosis",
    "senilegluteal": "Senile gluteal dermatosis",
    "senilepurpura": "Senile purpura",
    "skintag": "Skin tag",
    "softfibroma": "Soft fibroma",
    "squamouscellcarcinoma": "Squamous cell carcinoma",
    "staphylococcalscaldedskinsyndrome": "Staphylococcal scalded skin syndrome",
    "steatocystomamultiplex": "Steatocystoma multiplex",
    "striaedistensae": "Striae distensae",
    "subungalhematoma": "Subungual hematoma",
    "syphilis": "Syphilis",
    "syringoma": "Syringoma",
    "systemiccontactdermatitis": "Systemic contact dermatitis",
    "tattoo": "Tattoo",
    "telangiectasia": "Telangiectasia",
    "tineacorporis": "Tinea corporis",
    "tineacruris": "Tinea cruris",
    "tineafaciale": "Tinea faciei",
    "tineapedis": "Tinea pedis",
    "tineaversicolor": "Tinea versicolor",
    "toxicepidermalnecrolysis": "Toxic epidermal necrosis",
    "ulcer": "Ulcer",
    "urticaria": "Urticaria",
    "urticarialvasculitis": "Urticarial vasculitis",
    "urticariapigmentosa": "Urticaria pigmentosa",
    "varicella": "Varicella",
    "vascularmalformation": "Vascular malformation",
    "vasculitis": "Vasculitis",
    "venouslake": "Venous lake",
    "verrucaplana": "Verruca plana",
    "viralexanthem": "Viral exanthem",
    "vitiligo": "Vitiligo",
    "wart": "Wart",
    "xanthelasma": "Xanthelasma",
    "xanthoma": "Xanthoma",
    "xeroticeczema": "Xerotic eczema",
}


def dxcode_to_dxname(dx_code):
    """Convert a dx_code to its English diagnosis name."""
    return DX_MAP.get(dx_code, dx_code)


def get_center(img):
    """Crop the largest centered square from the input image."""
    h, w = img.shape[:2]
    size = min(h, w)
    y1 = (h - size) // 2
    x1 = (w - size) // 2
    return img[y1:y1 + size, x1:x1 + size]


def build_args2(meta=None, is_m2=False):
    """Build args2 payload (XML metadata tags for /api_m2, empty string for /api_m)."""
    if not is_m2:
        return ""
    meta = meta or {}
    keys = ("id", "race", "birth", "sex", "location", "pruritus", "pain", "onset")
    return "".join(f"<{k}>{meta.get(k, '')}</{k}>" for k in keys)


def modelderm(url, api_key, img_input, meta=None, filename="image.webp", timeout=30):
    """
    Send an image to the Model Dermatology REST API (/api_m or /api_m2).

    Args:
        url (str): Endpoint URL (e.g., 'https://app.whria.net/api_m' or '.../api_m2').
        api_key (str): API authentication key.
        img_input (str | np.ndarray): Local file path, image URL, or OpenCV/NumPy image array.
        meta (dict, optional): Metadata for /api_m2 (e.g., {'birth': 1980, 'sex': 'm', 'location': 'arm'}).
        filename (str, optional): Filename sent to the server when img_input is a NumPy array.
        timeout (int | float): Request timeout in seconds.

    Returns:
        dict: Parsed JSON response containing 'error_msg', 'cnn', and 'rcnn'.
    """
    # 1. Load image
    if isinstance(img_input, str):
        if img_input.startswith(("http://", "https://")):
            resp = requests.get(img_input, timeout=timeout)
            resp.raise_for_status()
            img_arr = np.frombuffer(resp.content, np.uint8)
            img = cv2.imdecode(img_arr, cv2.IMREAD_COLOR | cv2.IMREAD_IGNORE_ORIENTATION)
            filename = os.path.basename(urlparse(img_input).path) or filename
        else:
            img = cv2.imread(img_input, cv2.IMREAD_COLOR | cv2.IMREAD_IGNORE_ORIENTATION)
            filename = os.path.basename(img_input)
    elif isinstance(img_input, np.ndarray):
        img = img_input
    else:
        raise ValueError("img_input must be a file path, image URL, or numpy.ndarray")

    if img is None:
        raise ValueError(f"Failed to load image: {img_input}")

    # 2. Preprocess (center-crop; 256x256 for /api_m, max 1500x1500 for /api_m2)
    is_m2 = urlparse(url).path.rstrip("/").endswith("/api_m2")
    crop_img = get_center(img)
    if is_m2:
        if crop_img.shape[0] > 1500:
            crop_img = cv2.resize(crop_img, (1500, 1500), interpolation=cv2.INTER_AREA)
    else:
        crop_img = cv2.resize(crop_img, (256, 256), interpolation=cv2.INTER_CUBIC)
        

    # 3. Encode as WebP and send POST request
    imencoded = cv2.imencode(".webp", crop_img)[1].tobytes()
    files = [("file", (quote(filename), imencoded, "image/webp"))]
    data = {"args1": api_key, "args2": build_args2(meta, is_m2=is_m2)}

    res = requests.post(url, files=files, data=data, timeout=timeout)
    res.raise_for_status()
    return res.json()


def format_result(result, top_k=5):
    """Format API JSON response (cnn and rcnn) into readable text."""
    if result.get("error_msg"):
        return f"Error: {result['error_msg']}"

    lines = []

    # CNN result
    cnn = result.get("cnn") or {}
    lines.append(
        f"  [CNN] malignancy: {cnn.get('malignancy_output', 0):.1f}, "
        f"fine: {cnn.get('fine_output', 0):.1f}"
    )
    for idx, (dx_code, pred) in enumerate(cnn.get("predictions", [])[:top_k], start=1):
        lines.append(f"    Top {idx}: {dxcode_to_dxname(dx_code)} - {pred * 100:.1f}%")

    # R-CNN results (/api_m2)
    for box_idx, box in enumerate(result.get("rcnn") or [], start=1):
        bbox = f"({box['x1']:.1f}, {box['y1']:.1f}, {box['x2']:.1f}, {box['y2']:.1f})"
        lines.append(
            f"  [RCNN #{box_idx}] bbox={bbox}, "
            f"malignancy: {box.get('malignancy_output', 0):.1f}, "
            f"fine: {box.get('fine_output', 0):.1f}"
        )
        for idx, (dx_code, pred) in enumerate(box.get("predictions", [])[:top_k], start=1):
            lines.append(f"    Top {idx}: {dxcode_to_dxname(dx_code)} - {pred * 100:.1f}%")

    return "\n".join(lines)


if __name__ == "__main__":
    api_m_url = f"{BASE_URL.rstrip('/')}/api_m"
    api_m2_url = f"{BASE_URL.rstrip('/')}/api_m2"

    # Collect sample images
    img_root = "./testimgs"
    img_list = [
        os.path.join(root, fname).replace("\\", "/")
        for root, _, files in os.walk(img_root)
        for fname in sorted(files)
        if os.path.splitext(fname)[-1].lower() in (".jpg", ".jpeg", ".png", ".webp")
    ]

    if not img_list:
        print(f"No images found in {img_root}")
        sys.exit(0)

    print(f"### Found {len(img_list)} image(s) in {img_root}")

    # Example 1: /api_m (CNN classification)
    print(f"\n--- [Example 1] /api_m ({api_m_url}) ---")
    for idx, img_path in enumerate(img_list, start=1):
        print(f"({idx}/{len(img_list)}) {img_path}")
        result = modelderm(api_m_url, API_KEY, img_path)
        print(format_result(result))

    # Example 2: /api_m2 (CNN + R-CNN lesion detection, optional metadata)
    print(f"\n--- [Example 2] /api_m2 ({api_m2_url}) ---")
    for idx, img_path in enumerate(img_list, start=1):
        print(f"({idx}/{len(img_list)}) {img_path}")
        result = modelderm(api_m2_url, API_KEY, img_path)
        # Optional metadata: modelderm(api_m2_url, API_KEY, img_path, meta={"birth": 1980, "sex": "m"})
        print(format_result(result))

    # Example 3: OpenCV (NumPy) array or Image URL
    # img_cv2 = cv2.imread(img_list[0], cv2.IMREAD_COLOR | cv2.IMREAD_IGNORE_ORIENTATION)
    # result = modelderm(api_m_url, API_KEY, img_cv2, filename=os.path.basename(img_list[0]))
    # result = modelderm(api_m_url, API_KEY, "https://example.com/sample.jpg")
    # print(format_result(result))

    print("\nFINISHED")