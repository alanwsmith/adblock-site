#!/usr/bin/env python3

import glob
import os

from bs4 import BeautifulSoup

urls = []

def get_urls_from_content(content):
    soup = BeautifulSoup(content, 'html.parser')
    a_tags = soup.find_all('a')
    for a_tag in a_tags:
        urls.append(a_tag['href'])


def input_files():
  return [
    file for file in glob.glob(f"inputs/*.txt")
    if os.path.isfile(file)
  ]

def output_urls():
    url_set = set(urls)
    with open("output.txt", "w") as _out:
        for url in url_set:
            _out.write(f"{url}\n")


def process_files():
    for f in input_files():
        with open(f) as _in:
            get_urls_from_content(_in.read())




if __name__ == "__main__":
    process_files()
    output_urls()



