# ocr_locator.py

from paddleocr import PaddleOCR


class OCRLocator:

    def __init__(self):

        self.ocr = PaddleOCR(
            use_angle_cls=True,
            lang="ch"
        )

    def find_text(
        self,
        image_path,
        keyword
    ):

        result = self.ocr.ocr(
            image_path,
            cls=True
        )

        if not result:
            return None

        for line in result[0]:

            text = line[1][0]
            score = line[1][1]
            box = line[0]

            if keyword in text:

                x = int(
                    sum(
                        p[0] for p in box
                    ) / 4
                )

                y = int(
                    sum(
                        p[1] for p in box
                    ) / 4
                )

                return {
                    "text": text,
                    "score": score,
                    "x": x,
                    "y": y,
                    "bbox": box
                }

        return None

    def get_all_text(
        self,
        image_path
    ):

        result = self.ocr.ocr(
            image_path,
            cls=True
        )

        texts = []

        if result:

            for line in result[0]:

                texts.append(
                    line[1][0]
                )

        return texts