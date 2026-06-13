import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from app.locator.ocr_locator import OCRLocator

ocr = OCRLocator()

texts = ocr.get_all_text(
    "screenshots/home_page.png"
)

for text in texts:
    print(text)