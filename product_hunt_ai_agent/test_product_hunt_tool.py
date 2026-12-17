from tools.product_hunt_tools import searchProducts, getProductDetails 
from typing import Dict 
import json 

def writeFile(fileName : str, data : Dict):
    with open(fileName, "w") as f:
        f.write(json.dumps(data))
    print(f"Writing data to {fileName}")

if __name__ == "__main__":
    products = searchProducts("productivity")
    writeFile("test_ph_search.json", products)
    if len(products) > 0:
        productId = products[0]["product_id"]
        writeFile("test_ph_details.json", getProductDetails(productId=productId))