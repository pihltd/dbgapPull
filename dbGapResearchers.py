import requests
from bs4 import BeautifulSoup


phslist = ['phs004225']

for phs in phslist:
    if 'phs' in phs:
        url = f"https://dbgap.ncbi.nlm.nih.gov/beta/study/{phs}.v1.p1/#study"

        response = requests.get(url=url)
        
        soup = BeautifulSoup(response.content, 'html.parser')

        for i in soup:
            if i.string == 'Download list of all approved requesters':
                print(i)

        #print(soup.find_all("a"))