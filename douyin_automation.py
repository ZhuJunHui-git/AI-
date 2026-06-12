# douyin_automation.py

import time
import pyautogui
import pyperclip

from paddleocr import PaddleOCR
from window_manager import WindowManager


class DouyinAutomation:

    def __init__(self, app_path):

        self.window = WindowManager(
            app_path=app_path
        )

        self.ocr = PaddleOCR(
            use_angle_cls=True,
            lang="ch"
        )

    def launch_and_prepare(self):

        print("启动抖音...")

        self.window.launch_app()

        if not self.window.find_window():
            raise RuntimeError("未找到抖音窗口")

        self.window.activate_and_maximize()

        print("抖音窗口已激活")

    def screenshot(self):

        self.window.screenshot(
            "douyin_real.png"
        )

        return "douyin_real.png"

    def ocr_find_text(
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

    def find_search_box(self):

        image_path = self.screenshot()

        result = self.ocr_find_text(
            image_path,
            "搜索"
        )

        return result

    def click_search_box(self):

        result = self.find_search_box()

        if not result:

            print("未找到搜索框")

            return False

        x = result["x"]
        y = result["y"]

        print(
            f"点击搜索框坐标: ({x}, {y})"
        )

        pyautogui.click(
            x,
            y
        )

        time.sleep(1)

        return True

    def input_keyword(
        self,
        keyword
    ):

        pyperclip.copy(keyword)

        time.sleep(0.2)

        pyautogui.hotkey(
            "ctrl",
            "a"
        )

        time.sleep(0.2)

        pyautogui.hotkey(
            "ctrl",
            "v"
        )

        time.sleep(0.5)

        print(
            f"输入关键字: {keyword}"
        )

    def search_keyword(
        self,
        keyword
    ):

        success = self.click_search_box()

        if not success:
            return False

        self.input_keyword(
            keyword
        )

        time.sleep(0.5)

        # 第一次回车
        pyautogui.press(
            "enter"
        )

        time.sleep(1)

        # 第二次回车
        pyautogui.press(
            "enter"
        )

        print(
            f"搜索成功: {keyword}"
        )

        return True


if __name__ == "__main__":

    app_path = r"D:\软件\douyin\douyin.exe"

    douyin = DouyinAutomation(
        app_path=app_path
    )

    douyin.launch_and_prepare()

    douyin.search_keyword(
        "鹿晗"
    )