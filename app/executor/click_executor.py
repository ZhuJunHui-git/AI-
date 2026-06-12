# app/executor/click_executor.py

import pyautogui


class ClickExecutor:

    @staticmethod
    def click(x, y):

        print(f"点击坐标: {x}, {y}")

        pyautogui.moveTo(
            x,
            y,
            duration=0.3
        )

        pyautogui.click()