
import json
import urllib.request
import urllib.parse
import time
import re

CATEGORIES = [
    "milk",
    "cheese",
    "yogurt",
    "bread",
    "pasta",
    "rice",
    "chocolate",
    "cereal",
    "olive oil",
    "fruit juice",
    "biscuits",
    "coffee",
    "frozen food",
    "canned food",
    "snacks"
]

PRODUCTS_PER_CATEGORY = 30
products = {}
product_id = 1

for category in CATEGORIES:
    print(f"Downloading: {category}")

    params = urllib.parse.urlencode({
        "search_terms": category,
        "search_simple": 1,
        "action": "process",
        "json": 1,
        "page_size": PRODUCTS_PER_CATEGORY,
        "fields": "code,product_name,brands,categories,quantity,image_front_url,generic_name"
    })

    url = f"https://world.openfoodfacts.org/cgi/search.pl?{params}"

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "MiquelSupermercatProject/1.0"}
    )

    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            data = json.loads(response.read().decode("utf-8"))

        for item in data.get("products", []):
            name = item.get("product_name")

            if not name or not item.get("image_front_url"):
                continue

            barcode = item.get("code")

            if not barcode or barcode in products:
                continue

            products[barcode] = {
                "id": product_id,
                "name": name,
                "brand": item.get("brands", ""),
                "category": category,
                "price": None,
                "currency": "EUR",
                "image": item.get("image_front_url"),
                "description": item.get("generic_name", ""),
                "quantity": item.get("quantity", ""),
                "barcode": barcode
            }

            product_id += 1

        print(f"  Total collected: {len(products)}")
        time.sleep(1)

    except Exception as error:
        print(f"  Error downloading {category}: {error}")

result = {
    "source": "Open Food Facts",
    "price_note": "Prices unavailable; null means no verified price.",
    "products": list(products.values())
}

with open("products.json", "w", encoding="utf-8") as file:
    json.dump(result, file, ensure_ascii=False, indent=4)

print(f"\nFinished! Generated {len(products)} products.")
print("Saved to products.json")
