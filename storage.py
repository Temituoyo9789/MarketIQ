from pathlib import Path
import json
from typing import List,Dict, Any

path=Path("products.json")

def initializeStorage()->None:
    if not path.exists():
        with open(path,"w") as file:
            json.dump([],file,indent=4)
    print("File created successfully!")

def load_products()->List[Dict[str,Any]]:
    with open(path,"r") as file:
        products= json.load(file)
    return products

def save_products(products:List[Dict[str,Any]])->None:
    with open(path,"w") as file:
        json.dump(products,file,indent=4)