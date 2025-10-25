import pathlib
from typing import List

def get_cats_info(path: str) -> List[dict]:

    cats_info = []
    with open(path, 'r', encoding='utf-8') as file:
        for line in file:
            id, name, age = line.strip().split(',')
            cats_info.append({"id": id, "name": name, "age": age})
        
    return cats_info

cats = get_cats_info("cats_file.txt")

print(cats)



# Expected output:
# [
#     {"id": "60b90c1c13067a15887e1ae1", "name": "Tayson", "age": "3"},
#     {"id": "60b90c2413067a15887e1ae2", "name": "Vika", "age": "1"},
#     {"id": "60b90c2e13067a15887e1ae3", "name": "Barsik", "age": "2"},
#     {"id": "60b90c3b13067a15887e1ae4", "name": "Simon", "age": "12"},
#     {"id": "60b90c4613067a15887e1ae5", "name": "Tessi", "age": "5"},
# ]