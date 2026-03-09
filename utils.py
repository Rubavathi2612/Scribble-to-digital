import cv2
import numpy as np
import easyocr
import ssl
ssl._create_default_https_context = ssl._create_unverified_context

# Global reader
reader = None


def get_ocr_reader():
    """Initialize EasyOCR reader only once"""
    global reader

    if reader is None:
        reader = easyocr.Reader(['en'], gpu=False)

    return reader


def enhance_image(image):
    import cv2
import numpy as np

def enhance_image(image):
    img = np.array(image)

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Remove noise
    blur = cv2.GaussianBlur(gray, (5,5), 0)

    # Improve contrast
    thresh = cv2.adaptiveThreshold(
        blur,255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,11,2)

    return thresh

def extract_text(image):
    reader = easyocr.Reader(['en'], gpu=False)

    results = reader.readtext(image)

    text = ""
    for result in results:
        text += result[1] + " "

    return text