import time
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def upload_to_tiktok_auto(video_path, caption='Uploaded by AutoTool', wait_login=True, headless=False, timeout=120):
    options = webdriver.ChromeOptions()
    if headless:
        options.add_argument('--headless=new')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    options.add_argument('--disable-extensions')
    options.add_argument('--window-size=1200,900')
    # Use system chromium if available
    # options.binary_location = '/usr/bin/chromium'
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    try:
        driver.get('https://www.tiktok.com/upload?lang=en')
        wait = WebDriverWait(driver, 30)
        try:
            file_input = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='file']")))
        except TimeoutException:
            if wait_login:
                print('Please log in to TikTok in the opened browser window, then press Enter here to continue...')
                input()
                file_input = WebDriverWait(driver, timeout).until(EC.presence_of_element_located((By.XPATH, "//input[@type='file']")))
            else:
                raise
        print('Uploading file:', video_path)
        file_input.send_keys(os.path.abspath(video_path))
        # wait for caption box
        caption_selector_candidates = [
            "//div[contains(@data-e2e, 'caption-input')]", 
            "//div[contains(@class,'public-DraftStyleDefault-block')]",
            "//div[@contenteditable='true']",
            "//textarea"
        ]
        caption_box = None
        t0 = time.time()
        while time.time() - t0 < timeout:
            for sel in caption_selector_candidates:
                elems = driver.find_elements(By.XPATH, sel)
                if elems:
                    for e in elems:
                        if e.is_displayed():
                            caption_box = e
                            break
                if caption_box:
                    break
            if caption_box:
                break
            time.sleep(1)
        if caption_box:
            try:
                tag = caption_box.tag_name.lower()
                if tag in ('textarea','input'):
                    caption_box.clear()
                    caption_box.send_keys(caption)
                else:
                    driver.execute_script("arguments[0].innerText = arguments[1];", caption_box, caption)
            except Exception:
                try:
                    caption_box.send_keys(caption)
                except Exception:
                    pass
        # find post button
        post_selectors = [
            "//button[contains(., 'Post') or contains(., 'POST') or contains(., 'Publish') or contains(., 'Upload')]", 
            "//button[@data-e2e='post-button']",
        ]
        post_btn = None
        for sel in post_selectors:
            elems = driver.find_elements(By.XPATH, sel)
            for e in elems:
                if e.is_displayed() and e.is_enabled():
                    post_btn = e
                    break
            if post_btn:
                break
        if not post_btn:
            post_btn = WebDriverWait(driver, 60).until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Post') or contains(., 'Publish')]") ))
        print('Clicking Post...')
        driver.execute_script('arguments[0].click();', post_btn)
        time.sleep(5)
        print('Upload triggered.')
        time.sleep(8)
        return {'status':'ok','message':'uploaded (selenium triggered)'}
    finally:
        try:
            driver.quit()
        except Exception:
            pass
