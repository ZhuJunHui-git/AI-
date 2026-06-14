from app.core.douyin_automation import DouyinAutomation
from app.ai.case_generator import CaseGenerator
from app.runner.test_runner import TestRunner
from app.report.report_generator import ReportGenerator
from app.utils.logger import logger

APP_PATH = r"D:\软件\douyin\douyin.exe"

def main():

    douyin = DouyinAutomation(
        APP_PATH
    )

    douyin.open_app()

    generator = CaseGenerator()

    keywords = generator.generate_keywords(
        count=5
    )

    logger.info("开始AI测试")
    print(keywords)

    runner = TestRunner(
        douyin
    )

    results = []

    for keyword in keywords:

        result = runner.run_case(
            keyword
        )

        results.append(
            result
        )

    report = ReportGenerator()

    report.generate(
        results
    )


if __name__ == "__main__":
    main()
