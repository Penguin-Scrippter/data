#!/usr/bin/python3 
 

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from selenium.webdriver.common.keys import Keys



from rich import print

chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--window-size=1920x1080")
 
#file_path = input("Enter the file path:-  ")

with open("C:\\Users\\ravon\\Desktop\\bsnlalive.txt",'r') as url:
    url1 = url.readlines()
    url.close()
for i in url1:
    b = i.split('\n')[0]
    print(b)
    try:
        driver = webdriver.Chrome(chrome_options=chrome_options)
        driver.get(b)
        # a = str(b)
        driver.save_screenshot("C:\\Users\\ravon\\Desktop\\ss\\" + b.split("://")[1] + '.png')
        driver.close()
    except:
        print("[bold green] Something Wrong![/bold green] ")