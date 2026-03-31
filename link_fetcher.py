from bs4 import BeautifulSoup
from urllib.request import urlopen

url = "http://olympus.realpython.org"
link_url = url + "/profiles"

page = urlopen(link_url)
html = page.read().decode('utf-8')
print(html)

soup = BeautifulSoup(html, 'html.parser')
print(soup.get_text())
print(soup.find_all("a"))

for link in soup.find_all("a"):

    print(url + link["href"])