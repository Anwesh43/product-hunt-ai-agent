from services.product_hunt_service import ProductHuntService 

phs = ProductHuntService()

def searchProducts(query : str):
    print(f"Calling searchProducts tool for {query}")
    return phs.searchProducts(query=query)

def getProductDetails(productId : str):
    print(f"Calling getProductDetails tool for {productId}")
    return phs.getProductDetails(productId=productId)

def getTools():
    tools = []
    tools.append(searchProducts)
    tools.append(getProductDetails)
    return tools 

