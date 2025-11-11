import requests
from bs4 import BeautifulSoup as bs

linkFile = "links.txt"
headingFile = 'headings.txt'

links = []

with open(linkFile, 'r') as input:
    links = input.readlines()

links = [line.strip() for line in links]



with open(headingFile, 'w') as out:

    i = 0

    for link in links:
        response = requests.get(link)
        soup = bs(response.text, "html.parser")

        title = soup.find("h1")

        out.write(f"{title.text if title != None else '\n'}\n")

        i = i+1
        print(f"Processed link {i} of {len(links)}")
