from app.core.douyin_automation import DouyinAutomation
from app.locator.ocr_locator import OCRLocator
from app.ai.ai_assert import AIAssert

# 抖音路径

APP_PATH = r"D:\软件\douyin\douyin.exe"

# 测试关键词

KEYWORD = "洗衣凝珠"

def run_test():

    print("=" * 60)
    print("开始AI测试")
    print("=" * 60)

    # 1. 启动抖音
    douyin = DouyinAutomation(APP_PATH)

    douyin.open_app()

    # 2. 搜索关键词
    image_path = douyin.search_keyword(KEYWORD)

    print(f"\n搜索结果截图: {image_path}")

    # 3. OCR识别
    ocr = OCRLocator()

    texts = ocr.get_all_text(image_path)

    print("\nOCR识别结果：")
    print("-" * 60)

    for text in texts:
        print(text)

    print("-" * 60)

    # 4. AI断言
    ai_assert = AIAssert()

    result = ai_assert.assert_search_result(
        keyword=KEYWORD,
        ocr_texts=texts
    )

    print("\nAI断言结果：")
    print(result)

    # 5. 输出最终测试结果
    print("\n最终测试结果：")

    if "PASS" in result.upper():
        print("测试通过")
    else:
        print("测试失败")


if __name__ == "__main__":
    run_test()
