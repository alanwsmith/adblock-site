#!/usr/bin/env python3

# This script downloads all the raw files
# it saves the data in a file whose
# filename starts with the date and 
# then has the hash of the URL that's
# being pulled. 

import glob
import hashlib
import os
import requests

from datetime import datetime
from pathlib import Path

download_dir = "downloads"
files = []

def make_filename(string):
    d = datetime.now()
    date = d.strftime('%Y-%m-%d')
    hash = hashlib.sha256(bytes(string, encoding="utf-8")).hexdigest()
    return f"{download_dir}/{date}-{hash}.txt"

def make_file_list():
    with open("../0010_get_urls/output.txt") as _in:
        for line in _in.read().splitlines():
            files.append((line, make_filename(line)))

def download_files():
    for f in files:
        download_path = f"{download_dir}/{f[1]}"
        if not os.path.isfile(download_path):
            print(f"Downloading: {f[0]} - {f[1]}")
            download_file(f[0], f[1])
        else:
            print(f"Alread have: {f[0]} - {f[1]}")


def download_file(url, file_path):
    dir_path = os.path.dirname(file_path)
    Path(dir_path).mkdir(parents=True, exist_ok=True)
    with requests.get(url, stream=True) as response:
        if response.status_code == 200:
            tmp_file_path = f'{file_path}.tmp'
            with open(tmp_file_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            os.rename(tmp_file_path, file_path)

if __name__ == "__main__":
    make_file_list()
    download_files()
    print("Done downloading")


