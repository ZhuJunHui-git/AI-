from paddleocr import PaddleOCR


class TextLocator:

    def find_text(self, ocr_result, keyword):

        # result[0] = 当前图片所有OCR结果
        for item in ocr_result[0]:

            bbox = item[0]
            text = item[1][0]
            score = item[1][1]

            if keyword in text:

                x = int((bbox[0][0] + bbox[2][0]) / 2)
                y = int((bbox[0][1] + bbox[2][1]) / 2)

                return {
                    "text": text,
                    "score": score,
                    "x": x,
                    "y": y,
                    "bbox": bbox
                }

        return None


# 初始化OCR
ocr = PaddleOCR(
    use_angle_cls=True,
    lang="ch"
)

# 识别图片
result = ocr.ocr(
    "douyin_real.png",
    cls=True
)

# 创建定位器
locator = TextLocator()

# 查找包含“搜索”的文字
search_box = locator.find_text(
    ocr_result=result,
    keyword="搜索"
)

print("定位结果：")
print(search_box)