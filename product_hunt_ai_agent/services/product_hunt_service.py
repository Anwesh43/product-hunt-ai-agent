from services.base_http_client import BaseHTTPClient 
from dotenv import load_dotenv
import os 

load_dotenv()

class ProductHuntService:
    def __init__(self):
        self.client = BaseHTTPClient(os.environ["SERP_BASE_URL"])
        self.apiKey = os.environ["SERP_API_KEY"]

    def _handleError(self, message : str):
        print("Error", message)
        return {
            "status": "Error",
            "message": message 
        }
    def searchProducts(self, query : str):
        try:
            qpParams = {
                "engine": "product_hunt", 
                "api_key": self.apiKey,
                "q":query
            }
            keys = ["product_id", "title"]
            response = self.client.getCall("search", qpParams=qpParams)
            results = []
            if "organic_results" in response:
                organicResults = response["organic_results"]
                for organicResult in organicResults:
                    obj = {}
                    for key in keys:
                        if key in organicResult:
                            obj[key] = organicResult[key]
                    results.append(obj)
            return results 
        except Exception as e:
            return self._handleError(str(e))

    def getProductDetails(self, productId : str):
        try:
            qpParams = {
                "engine": "product_hunt_overview",
                "product_id": productId, 
                "api_key": self.apiKey
            }
            response = self.client.getCall("search", qpParams=qpParams)
            results = {}
            if "product_results" in response:
                results = response["product_results"]
            return results 
        except Exception as e:
            return self._handleError(str(e))
