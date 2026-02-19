import requests
from datetime import datetime
from time import sleep

url = "https://www.youtube.com"
while True:
    sleep(6)

    respons = requests.get(url)
    status = respons.status_code

    now = datetime.now()

    with open("log.txt", "a") as f:
        f.write(f"{now}: {url} = {status}\n ")

        print("Log Updated")