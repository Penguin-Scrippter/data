#!/usr/bin/env pyhton3 


import requests 
from requests import get


print("This is the Simple Web Scrapper")

url = input("Enter a valid Url:-     ")

def web_scrapper(p1):
    req = get(p1)
    print(req.content)



web_scrapper(url)