from app.core.douyin_automation import DouyinAutomation
from app.locator.ocr_locator import OCRLocator
from app.ai.ai_assert import AIAssert

from app.report.report_generator import ReportGenerator
from app.report.html_report_generator import HTMLReportGenerator

from app.utils.logger import logger


APP_PATH = r"D:\软件\douyin\douyin.exe"


def run_full_test(keywords,task_status=None):

    logger.info("=" * 60)
    logger.info("开始执行AI自动化测试")
    logger.info(f"测试关键词：{keywords}")
    logger.info("=" * 60)

    results = []

    try:

        # 初始化
        douyin = DouyinAutomation(APP_PATH)
        ocr = OCRLocator()
        ai_assert = AIAssert()

        # 启动抖音
        logger.info("启动抖音")

        douyin.open_app()

        total = len(keywords)

        # 循环执行
        for index, keyword in enumerate(
            keywords,
            start=1
        ):
            if task_status:

                task_status["current_index"] = index

                task_status["current_keyword"] = keyword

                task_status["progress"] = int(
                    index / len(keywords) * 100
                )

            logger.info(
                f"[{index}/{total}] "
                f"开始测试关键词：{keyword}"
            )

            try:

                # =====================
                # 搜索
                # =====================

                image_path = douyin.search_keyword(
                    keyword
                )

                logger.info(
                    f"截图保存成功：{image_path}"
                )

                # =====================
                # OCR识别
                # =====================

                texts = ocr.get_all_text(
                    image_path
                )

                logger.info(
                    f"OCR识别到 "
                    f"{len(texts)} 条文本"
                )

                # =====================
                # AI断言
                # =====================

                result = (
                    ai_assert.assert_search_result(
                        keyword=keyword,
                        ocr_texts=texts
                    )
                )

                logger.info(
                    f"AI断言结果：{result}"
                )

                # =====================
                # 保存结果
                # =====================

                results.append({

                    "keyword": keyword,

                    "result": result,

                    "ocr_texts": texts,

                    "screenshot": image_path

                })

            except Exception as e:

                logger.error(
                    f"{keyword} 测试失败：{e}"
                )

                results.append({

                    "keyword": keyword,

                    "result": "FAIL",

                    "ocr_texts": [],

                    "screenshot": "",

                    "error": str(e)

                })

        # =====================
        # JSON报告
        # =====================

        logger.info(
            ">>> 开始生成JSON报告"
        )

        report = ReportGenerator()

        report.generate(
            results
        )

        logger.info(
            ">>> JSON报告生成完成"
        )

        # =====================
        # HTML报告
        # =====================

        logger.info(
            ">>> 开始生成HTML报告"
        )

        html_report = (
            HTMLReportGenerator()
        )

        html_report.generate(
            results
        )

        logger.info(
            ">>> HTML报告生成完成"
        )

        logger.info("=" * 60)
        logger.info("全部测试完成")
        logger.info("=" * 60)
        if task_status:

            task_status["state"] = "finished"

            task_status["progress"] = 100

        return results

    except Exception as e:

        if task_status:

            task_status["state"] = "error"

        logger.error(
            f"测试流程异常：{e}"
        )

        raise