from pathlib import Path
import json

path=Path("products.json")

def initializeStorage():
    if not path.exists():
        with open(path,"w") as file:
            json.dump([],file,indent=4)
    print("File created successfully!")

def load_products():
    with open(path,"r") as file:
        products= json.load(file)
    return products

def save_products(products):
    with open(path,"w") as file:
        json.dump(products,file,indent=4)