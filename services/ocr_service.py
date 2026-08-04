import cv2
import easyocr

from services.invoice_parser import parse_invoice

# Load EasyOCR model once
reader = easyocr.Reader(['en'], gpu=False)


def preprocess_image(image_path):
    """
    Improve image quality before OCR.
    """

    image = cv2.imread(image_path)

    if image is None:
        return image_path

    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Enlarge image
    gray = cv2.resize(
        gray,
        None,
        fx=2,
        fy=2,
        interpolation=cv2.INTER_CUBIC
    )

    # Reduce noise
    gray = cv2.GaussianBlur(gray, (3, 3), 0)

    # Sharpen image
    kernel = [
        [0, -1, 0],
        [-1, 5, -1],
        [0, -1, 0]
    ]

    import numpy as np

    sharpen = cv2.filter2D(
        gray,
        -1,
        np.array(kernel)
    )

    processed_path = image_path.replace(".", "_processed.")

    cv2.imwrite(
        processed_path,
        sharpen
    )

    return processed_path


def extract_invoice_details(image_path):

    processed_image = preprocess_image(image_path)

    result = reader.readtext(processed_image)

    text = "\n".join(
        [item[1] for item in result]
    )

    invoice = parse_invoice(text)

    invoice["raw_text"] = text

    return invoice