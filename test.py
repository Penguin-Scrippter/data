#!/usr/bin/python3 


from bs4 import BeautifulSoup
import requests
from string import *


url = input("Enter a valid url: -")
b = "/admin"
urls = []
_urls = []

url1 = requests.get(url)

file1 = url1.text
bs = BeautifulSoup(file1,"html.parser")
for link in bs.find_all('a'):
    u = str(link.get('href'))
    if u.startswith("http") or u.startswith("https"):
        _urls.append(u)
    else:
        pass

for i in _urls:
    url = i + b
    req = requests.get(url)
    if req.status_code == 200: 
        print(url)
    else :
        pass




