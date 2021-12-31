#!/usr/bin/python3 


import requests

from rich import print



with open("C:\\Users\\ravon\\Desktop\\bsnlalive.txt",'r') as url:
    url1 = url.readlines()
    url.close()
for i in url1:
    b = i.split('\n')[0] + str("/login.php")
    try:
        req = requests.get(b)
        if req.status_code == 200 :
            print("[bold red] [+] [/bold red] "f"[bold green]{b}[/bold green]")
        else:
            pass
    except:
        pass

