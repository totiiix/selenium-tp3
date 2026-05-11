import os
from datetime import datetime


def take_screenshot(driver, name):
    os.makedirs("screenshots", exist_ok=True)
    filename = f"screenshots/{name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    driver.save_screenshot(filename)
    return filename
