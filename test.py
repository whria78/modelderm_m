###
### Model Dermatology REST API
### Han Seung Seog (whria78@snu.ac.kr)
###


server_url = 'https://t.modelderm.com/api_m'
api_key = ""

import os
import sys
import json
import cv2
import numpy as np
import requests

# For Python 2 / Python 3 compatibility
try:
    import urllib.parse as myurl
except ImportError:
    import urllib as myurl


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


# For Unicode filename support
def custom_filename(x):
    return myurl.quote(x)


def dxcode_to_dxname(dx_code):
    """Convert a dx_code to its English diagnosis name (fallback to dx_code if not found)."""
    return DX_MAP.get(dx_code, dx_code)


def format_topdx(result_raw, top_k=5):
    """Parse API JSON response and format Top-K diagnoses with probabilities (%)."""
    data = json.loads(result_raw)

    if data.get("error_msg"):
        return f"Error: {data['error_msg']}"

    topdx_list = data.get("topdx_list", [])[:top_k]
    lines = []
    for idx, item in enumerate(topdx_list, start=1):
        dx_name = dxcode_to_dxname(item["dx_code"])
        prob_pct = item["pred"] * 100
        lines.append(f"  Top {idx}: {dx_name} - {prob_pct:.1f}%")

    return "\n".join(lines)


def get_center(img_org):
    """Crop the largest centered square from the input image."""
    h, w = img_org.shape[:2]
    if h > w:
        y1 = int((h - w) / 2)
        y2 = y1 + w
        x1, x2 = 0, w
    else:
        y1, y2 = 0, h
        x1 = int((w - h) / 2)
        x2 = x1 + h
    return img_org[y1:y2, x1:x2]


def modelderm(url, api_key, img_input, meta_=None, filename="image.webp"):
    """
    Send an image to the Model Dermatology REST API.

    Args:
        url (str): API endpoint URL.
        api_key (str): API authentication key.
        img_input (str | np.ndarray): Local file path, image URL, or OpenCV/NumPy image array.
        meta_ (any, optional): Reserved metadata parameter.
        filename (str, optional): Filename sent to the server when img_input is a NumPy array.
    """
    img_org = None

    # 1. Load image based on input type
    if isinstance(img_input, str):
        if img_input.startswith(("http://", "https://")):
            resp = requests.get(img_input, timeout=10)
            resp.raise_for_status()
            img_array = np.frombuffer(resp.content, np.uint8)
            img_org = cv2.imdecode(img_array, cv2.IMREAD_COLOR | cv2.IMREAD_IGNORE_ORIENTATION)
            url_name = os.path.basename(myurl.urlparse(img_input).path)
            if url_name:
                filename = url_name
        else:
            img_org = cv2.imread(img_input, cv2.IMREAD_COLOR | cv2.IMREAD_IGNORE_ORIENTATION)
            filename = os.path.basename(img_input)
    elif isinstance(img_input, np.ndarray):
        img_org = img_input
    else:
        raise ValueError("img_input must be a file path, image URL, or numpy.ndarray")

    if img_org is None:
        raise ValueError(f"Failed to load image: {img_input}")

    # 2. Center-crop to square and resize to 256x256
    crop_img = get_center(img_org)
    resized_img = cv2.resize(crop_img, (256, 256), interpolation=cv2.INTER_CUBIC)

    # 3. Encode as WebP and send POST request
    imencoded = cv2.imencode(".webp", resized_img)[1].tobytes()

    args1_ = api_key
    args2_ = ''

    file_ = [('file', (custom_filename(filename), imencoded, 'Content-Type:image'))]
    data_ = {'args1': args1_, 'args2': args2_}

    res = requests.post(url, files=file_, data=data_)
    return res.content


if __name__ == "__main__":
    ### Server Configuration ###

    img_list = []
    img_root = './testimgs'
    for root, dirs, files in os.walk(img_root):
        for fname in files:
            ext = os.path.splitext(fname)[-1].lower()
            if ext in (".jpg", ".jpeg", ".png", ".webp"):
                img_path = os.path.join(root, fname)
                img_list.append(img_path.replace('\\', '/'))

    if len(img_list) == 0:
        print("No files found in %s" % img_root)
        sys.exit(0)
    print("### %d files found in %s." % (len(img_list), img_root))

    # ==========================================
    # Example 1: Call directly with a local file path
    # ==========================================
    print("\n--- [Example 1] Calling with file path ---")
    for processed_, img_path in enumerate(img_list):
        print("Processing (%d/%d) : %s" % (processed_ + 1, len(img_list), img_path))
        result_raw = modelderm(server_url, api_key, img_path).decode('unicode_escape')
        print(format_topdx(result_raw))

    # ==========================================
    # Example 2: Call with an OpenCV (NumPy) array
    # ==========================================
    print("\n--- [Example 2] Calling with OpenCV (NumPy) array ---")
    for processed_, img_path in enumerate(img_list):
        print("Processing (%d/%d) : %s" % (processed_ + 1, len(img_list), img_path))
        img_cv2 = cv2.imread(img_path, cv2.IMREAD_COLOR | cv2.IMREAD_IGNORE_ORIENTATION)
        # Pass `filename` explicitly to preserve the original filename on the server
        result_raw = modelderm(server_url, api_key, img_cv2, filename=os.path.basename(img_path)).decode('unicode_escape')
        print(format_topdx(result_raw))

    # Example 3 (Reference): Calling with an image URL
    # result_raw = modelderm(server_url, api_key, "https://example.com/sample.jpg").decode('unicode_escape')
    # print(format_topdx(result_raw))

    print("\nFINISHED")
