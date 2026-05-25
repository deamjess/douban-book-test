"""
截图工具
"""
import os
import time


def save_screenshot(driver, name="screenshot"):
    os.makedirs("screenshots", exist_ok=True)
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    filename = f"{name}_{timestamp}.png"
    path = os.path.join("screenshots", filename)
    driver.save_screenshot(path)
    print(f"截图已保存：{path}")
    return path
