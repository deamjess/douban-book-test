"""
pytest 全局配置
"""
import pytest
import os
import time
import csv
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver", None)
        if driver:
            screenshots_dir = "screenshots"
            os.makedirs(screenshots_dir, exist_ok=True)
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            filename = f"{item.name}_{timestamp}.png"
            filepath = os.path.join(screenshots_dir, filename)
            driver.save_screenshot(filepath)
            print(f"\n测试失败，截图已保存：{filepath}")


def load_csv(file_path):
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"csv文件未找到：{file_path}")
    with path.open(encoding='utf-8') as f:
        return list(csv.DictReader(f))
