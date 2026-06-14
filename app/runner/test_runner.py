from app.locator.ocr_locator import OCRLocator
from app.ai.ai_assert import AIAssert
from app.report.html_report_generator import HTMLReportGenerator
from app.utils.logger import logger

class TestRunner:


    def __init__(self, douyin):
        self.douyin = douyin
        self.ocr = OCRLocator()
        self.ai_assert = AIAssert()

    def run_case(self, keyword):

        logger.info(f"\n执行测试: {keyword}")

        image_path = self.douyin.search_keyword(
            keyword
        )

        texts = self.ocr.get_all_text(
            image_path
        )

        result = self.ai_assert.assert_search_result(
            keyword=keyword,
            ocr_texts=texts
        )

        return {
            "keyword": keyword,
            "result": result,
            "ocr_texts": texts,
            "ai_reason": result,
            "screenshot": image_path
        }



    html_report = HTMLReportGenerator()
    html_report.generate()