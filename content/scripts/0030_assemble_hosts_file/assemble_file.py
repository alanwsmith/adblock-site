#!/usr/bin/env python3

import os
import glob
import re

from string import Template

source_dir = "../0020_download_hostname_lists/downloads"

domains = []

allow_domains = [r'\.github\.com$']

def entries():
    d_set = set(domains)
    d_list = list(d_set)
    d_list.sort()
    return "\n".join([f"0.0.0.0\t{x}" for x in d_list])


def input_files():
  return [
    file for file in glob.glob(f"{source_dir}/*")
    if os.path.isfile(file)
  ]


def load_domains():
    for input_file in input_files():
        process_file(input_file)


def output_file():
    with open("template.txt") as _template:
        template = Template(_template.read())
        data = {
                "SOURCES": sources(),
                "ENTRIES": entries()
        }
        with open("../../hosts.txt", "w") as _out:
            _out.write(
                template.substitute(data)
            )


def process_file(path):
    print(f"Loading: {path}")
    with open(path) as _in:
        for line in _in.read().splitlines():
            line = line.strip()
            parts = re.split(r'\s+', line)
            if parts[0] == "0.0.0.0":
                if re.search(r'\S\.[a-zA-Z]+$', parts[1]):
                    if not re.search(r'#', parts[1]):
                        domains.append(parts[1])


def sources():
    with open("../0010_get_hostname_urls/output.txt") as _in:
        return "\n".join([f"# - {x}" for x in _in.read().splitlines()])



if __name__ == "__main__":
    load_domains()
    output_file()
    print("Process coplete")

