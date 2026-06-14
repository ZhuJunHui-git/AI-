# window_manager.py

import time
import subprocess
import win32gui
import win32con
from PIL import ImageGrab


class WindowManager:
    def __init__(self, app_path=None, window_title="抖音"):
        """
        app_path: 抖音程序的绝对路径
        window_title: 窗口标题，用于查找窗口句柄
        """
        self.app_path = app_path
        self.window_title = window_title
        self.hwnd = None

    def launch_app(self):
        """启动抖音"""
        if not self.app_path:
            raise ValueError("请提供抖音程序路径 app_path")
        subprocess.Popen(self.app_path)
        time.sleep(5)  # 等待程序启动

    def find_window(self):
        """查找窗口句柄"""
        hwnd_list = []

        def callback(hwnd, extra):
            title = win32gui.GetWindowText(hwnd)
            if self.window_title in title:
                hwnd_list.append(hwnd)
            return True

        win32gui.EnumWindows(callback, None)
        if hwnd_list:
            self.hwnd = hwnd_list[0]
            return self.hwnd
        return None

    def activate_and_maximize(self):
        """最大化窗口"""

        if not self.hwnd:
            raise RuntimeError("窗口句柄未找到")

        try:

            # 恢复窗口
            win32gui.ShowWindow(
                self.hwnd,
                win32con.SW_RESTORE
            )

            time.sleep(0.5)

            # 最大化
            win32gui.ShowWindow(
                self.hwnd,
                win32con.SW_MAXIMIZE
            )

            time.sleep(1)

            print("窗口最大化成功")

        except Exception as e:

            print(
                f"窗口最大化失败:{e}"
            )

    def screenshot(
        self,
        save_path="screenshots/home_page.png"
    ):

        if not self.hwnd:
            raise RuntimeError("窗口句柄未找到")

        left, top, right, bottom = win32gui.GetWindowRect(
            self.hwnd
        )

        img = ImageGrab.grab(
            bbox=(left, top, right, bottom)
        )

        img.save(save_path)

        print(
            f"截图完成，保存为 {save_path}"
        )

        return {
            "image_path": save_path,
            "left": left,
            "top": top,
            "right": right,
            "bottom": bottom
        }
    def launch_and_screenshot(self, save_path="screenshot.png"):
        """一键启动、最大化、截图"""
        self.launch_app()
        if not self.find_window():
            raise RuntimeError("未找到抖音窗口")
        self.activate_and_maximize()
        self.screenshot(save_path)

# 使用示例：
# wm = WindowManager(app_path=r"D:\软件\douyin\douyin.exe")
# wm.launch_and_screenshot("douyin_real.png")