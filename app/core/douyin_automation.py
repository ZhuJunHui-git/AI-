# douyin_automation.py

import time
import pyautogui
import pyperclip
import os
from datetime import datetime
from app.core.window_manager import WindowManager
from paddleocr import PaddleOCR
from app.core.cache_manager import CacheManager



class DouyinAutomation:
    def __init__(self, app_path):
        """
        app_path: 抖音程序绝对路径
        """
        self.window = WindowManager(app_path=app_path)
        self.ocr = PaddleOCR(use_angle_cls=True, lang="ch")  # 中文识别
        self.cache = CacheManager()
        self.search_box_pos = self.cache.get_search_box()  # 读取缓存坐标

    def open_app(self):
        """启动抖音并最大化窗口"""
        self.window.launch_app()
        if not self.window.find_window():
            raise RuntimeError("未找到抖音窗口")
        self.window.activate_and_maximize()

    def screenshot(
        self,
        save_path="screenshots/home_page.png"
    ):
        self.window.screenshot(save_path)
        return save_path

    def ocr_find_search_box(self, image_path):


        result = self.ocr.ocr(
            image_path,
            cls=True
        )

        if not result:
            return None

        # 第一优先级
        target_text = "搜索你感兴趣的内容"

        for line in result[0]:

            text = line[1][0]
            score = line[1][1]
            box = line[0]

            print(text)

            if target_text in text:

                x = int(sum([p[0] for p in box]) / 4)
                y = int(sum([p[1] for p in box]) / 4)

                print(
                    f"命中搜索框: {text}"
                )

                return {
                    "text": text,
                    "score": score,
                    "x": x,
                    "y": y,
                    "bbox": box
                }

        print("未找到搜索框")

        return None


    

    def get_search_box_position(self):
        """
        获取搜索框坐标
        首次OCR定位
        后续读取缓存
        """

        
        if self.search_box_pos:
            print("使用缓存坐标")
            return self.search_box_pos

        print("首次OCR定位搜索框")

        image_path = self.screenshot()

        pos = self.ocr_find_search_box(
            image_path,
        )

        if pos:

            self.cache.save_search_box(
                pos["x"],
                pos["y"]
            )

            self.search_box_pos = pos

            print(
                f"缓存搜索框坐标: "
                f"x={pos['x']} "
                f"y={pos['y']}"
            )

        return pos


    def click_search_box(self):
        """点击搜索框"""
        pos = self.get_search_box_position()
        if not pos:
            print("OCR定位失败，无法点击搜索框")
            return False
        pyautogui.click(pos["x"], pos["y"])
        time.sleep(0.2)
        return True

    def search_keyword(self, keyword):

        success = self.click_search_box()

        if not success:
            return False

        time.sleep(1)

        pyautogui.hotkey(
            "ctrl",
            "a"
        )

        pyperclip.copy(
            keyword
        )

        pyautogui.hotkey(
            "ctrl",
            "v"
        )

        time.sleep(0.5)

        pyautogui.press("enter")
        pyautogui.press("enter")

        print(
            f"搜索关键字: {keyword}"
        )

        time.sleep(3)

        return self.capture_search_result()

    def capture_search_result(self):

        os.makedirs(
            "screenshots/history",
            exist_ok=True
        )

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        save_path = (
            f"screenshots/history/"
            f"result_{timestamp}.png"
        )

        self.window.screenshot(
            save_path
        )

        print(
            f"搜索结果页截图完成: {save_path}"
        )

        return save_path


# 使用示例
if __name__ == "__main__":
    # 替换成你抖音的实际路径
    app_path = r"D:\软件\douyin\douyin.exe"
    douyin = DouyinAutomation(app_path=app_path)
    douyin.open_app()
    result_img = douyin.search_keyword("洗衣凝珠")
    print(f"搜索结果截图路径: {result_img}")
def __init__(self, app_path):


    self.search_box_pos = self.cache.get_search_box()

    print(
        "读取缓存:",
        self.search_box_pos
    )