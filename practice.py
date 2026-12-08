import os

lines = []

with open("sample.log",encoding="utf-8") as f:
    lines = f.readlines()


for line in lines:
    if "ERROR" in line:
        print(line.strip())
    else:
        print(line.strip())

