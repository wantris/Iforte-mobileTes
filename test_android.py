from appium import webdriver
from appium.options.common import AppiumOptions
from appium.webdriver.common.appiumby import AppiumBy
import time

options = AppiumOptions()
options.load_capabilities({
  "platformName": "Android",
  "appium:platformVersion": "15",
  "appium:deviceName": "RRCW307WGZH",
  "appium:automationName": "UiAutomator2",
  "appium:appPackage": "com.kledopos.app",
  "appium:appActivity": ".MainActivity"
})

# connect ke Appium server
driver = webdriver.Remote("http://127.0.0.1:4723", options=options)

try:
    time.sleep(3)

    # Cari field email by UiSelector
    email_field = driver.find_element(
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().text("Masukkan email Anda")'
    )
    email_field.click()
    email_field.send_keys("nadiwacik1@gmail.com")

    # Cari field password by UiSelector
    password_field = driver.find_element(
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().text("Masukkan kata sandi Anda")'
    )
    password_field.click()
    password_field.send_keys("Wacik004")

    # Cari tombol masuk by UiSelector
    login_button = driver.find_element(
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().description("Masuk")'
    )
    login_button.click()

    time.sleep(5)

finally:
    driver.quit()