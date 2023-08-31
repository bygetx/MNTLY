import sys
import os
import selenium

from selenium.webdriver.common.by import By


from src.logger import logging
from src.exception import CustomException



class SeleniumScrapConfig:
    def __init__(self, file_name):
        self.data_file_path = os.path.join("artifacts", f"{file_name}.json")



class SeleniumScrap():
    def __init__(self, file_name):
        self.selenium_scrap_config = SeleniumScrapConfig(file_name)
    def initiate_get_url(self,url):
        logging.info("entered getting url to scrap")
        try:
            driver = selenium.webdriver.Chrome()
            driver.get(url)
            title = driver.title
            print(f"title is : {title}")
            driver.implicitly_wait(9)
        except Exception as e:
            raise CustomException(e,sys)



if __name__ == "__main__":
    try:
        selenium_scrap = SeleniumScrap("amazon")
        print(selenium_scrap.selenium_scrap_config.data_file_path)
        selenium_scrap.initiate_get_url(url = "https://www.selenium.dev/documentation/webdriver/getting_started/first_script/")

    except Exception as e:
        raise CustomException(e,sys)