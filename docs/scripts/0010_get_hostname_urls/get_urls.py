#!/usr/bin/env python3

import glob
import os

from bs4 import BeautifulSoup

urls = []

# URLs to skip since they weren't working properly
skip_urls = []
#     "https://osint.digitalside.it/Threat-Intel/lists/latestips.txt",
#     "https://osint.digitalside.it/Threat-Intel/lists/latestdomains.txt",
#     "https://osint.digitalside.it/Threat-Intel/lists/latesturls.txt",
#     "https://osint.digitalside.it/Threat-Intel/lists/latestdomains.piHole.txt",

def get_urls():
    with open("../_inputs/hostfile.txt") as _in:
        get_urls_from_content(_in.read())


def get_urls_from_content(content):
    soup = BeautifulSoup(content, 'html.parser')
    a_tags = soup.find_all('a')
    for a_tag in a_tags:
        if a_tag['href'] not in skip_urls:
            urls.append(a_tag['href'])


def output_urls():
    url_set = set(urls)
    url_list = list(url_set)
    url_list.sort()
    with open("output.txt", "w") as _out:
        for url in url_list:
            _out.write(f"{url}\n")


if __name__ == "__main__":
    get_urls()
    output_urls()

