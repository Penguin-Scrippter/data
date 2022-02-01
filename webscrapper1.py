#!/usr/bin/python3 



from turtle import title
from urllib.request import urlopen
from urllib.error import HTTPError
from bs4 import BeautifulSoup
from urllib.error import URLError

url = input("Enter a valid URL:-    ")
def gettittle(ab):
    try:
        a = urlopen(ab)
    except HTTPError as e:
        return None
    try:
        bs = BeautifulSoup(a.read(),'lxml')
        title = bs.title
    except AttributeError as e:
        return None
    return title
title = gettittle(url)
if title == None:
    print("title not found")
else:
    print(title)
