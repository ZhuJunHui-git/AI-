# app/executor/input_executor.py

import pyautogui
import time


class InputExecutor:

    @staticmethod
    def input_text(text):

        time.sleep(0.5)

        pyautogui.write(
            text,
            interval=0.05
        )

        time.sleep(0.5)

        pyautogui.press("enter")