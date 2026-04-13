import requests

def get_product_by_barcode(barcode):
    url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"

    try:
        res = requests.get(url, timeout=5)

        
        if res.status_code != 200:
            return {"error": "API not reachable"}

        
        data = res.json()

        if data.get("status") == 1:
            product = data["product"]

            return {
                "name": product.get("product_name", "Unknown"),
                "brand": product.get("brands", "Unknown"),
                "category": product.get("categories", "Unknown")
            }

        return {"error": "Product not found"}

    except Exception as e:
        return {"error": str(e)}