import cv2
import pytesseract
import numpy as np

from services.invoice_parser import parse_invoice


def preprocess_image(image_path):

    image = cv2.imread(image_path)

    if image is None:
        return image_path

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    gray = cv2.resize(
        gray,
        None,
        fx=2,
        fy=2,
        interpolation=cv2.INTER_CUBIC
    )

    gray = cv2.GaussianBlur(gray, (3, 3), 0)

    kernel = np.array([
        [0, -1, 0],
        [-1, 5, -1],
        [0, -1, 0]
    ])

    sharpen = cv2.filter2D(
        gray,
        -1,
        kernel
    )

    processed_path = image_path.replace(".", "_processed.")

    cv2.imwrite(
        processed_path,
        sharpen
    )

    return processed_path


def extract_invoice_details(image_path):

    processed_image = preprocess_image(image_path)

    text = pytesseract.image_to_string(
        processed_image,
        lang="eng"
    )

    invoice = parse_invoice(text)

    invoice["raw_text"] = text

    return invoice
