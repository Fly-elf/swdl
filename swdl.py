#! /usr/bin/env python3

import sys
import requests

# CONSTANTS
API = "https://www.swisstransfer.com/api"
DEFAULT_HEADERS = {
    "User-Agent": "swisstransfer-webext/1.0",
    "Cookie": "webext=1",
    "Referer": "swish/1.0.2",
}


# Get swissTransfer urls from the command line (argv)
# or ask the user to input them 
def parseUrls():
    urls = []
    if len(sys.argv) < 2:
        urls = input("url: ").split(" ")
    else:
        urls = sys.argv[1:]
    if len(urls) == 0:
        print("[ERR]\t You need to provide a SwissTransfer URL")
        exit(1)
    return urls


# From the given url ID returns a dict with:
#   key: file name
#   value: direct download url
# It return a dictionary because there could be multiple files inside a link
def getFiles(id: str):
    files = dict()
    resp = requests.get(f'{API}/links/{id}', headers=DEFAULT_HEADERS)

    if resp.status_code != 200:     # Error
        print("[ERR]\t Invalid URL or network error")
        print(f'\t \tURL: {url}')
        print(f'\t \tRequest: {resp.url}')
        print(f'\t \tStatus Code: {resp.status_code}')
        exit(1)

    resp = resp.json()["data"]      # Parse response
    for file in resp["container"]["files"]:
        link = f'https://{resp["downloadHost"]}/api/download/{id}/{file["UUID"]}'
        files[file["fileName"]] = link
    return files
    

if __name__ == '__main__':
    urls = parseUrls()
    for url in urls:
        linkUUID = url.split("/")[-1]

        # if there is multiple urls print its id
        if len(urls) != 1:
            print(f'ID: {linkUUID}')
            
        # print fileName -> link
        files = getFiles(linkUUID)
        for name, link in files.items():
            if len(urls) != 1:
                print("\t", end="")
            print(f'{name}  ->  {link}')
        print("\n")


        