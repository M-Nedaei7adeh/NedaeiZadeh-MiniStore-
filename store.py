#mohammad nedaeizadeh
#store class for managing store products by the administrator

import json
import os
from product import Product

class Store:
    def __init__(self):
        self.products: list[Product] = [] #product List
        self.data_file = "data/store_data.json" #data storage file path
        self.load_data() #loads products from json file at runtime

    #adding a new product or increasing the inventory of an existing product
    def add_product(self, name: str, category: str, price: float, stock: int) -> None:
        existing = self.find_product(name)
        if existing:
            existing.stock += stock
        else:
            self.products.append(Product(name, category, price, stock))
        self.save_data()
    
    #show product list
    def list_products(self) -> None:
        if not self.products:
            print("There are no products in the store!!!see you later my friend")
        else:
            print("\n Available Products:")
            for i, p in enumerate(self.products, 1):
                print(f"[{i}] {p}")

    #search for a product by name
    def find_product(self, name: str):
        for p in self.products:
            if p.name.lower() == name.lower():
                return p
        return None
    
    #lave products in JSON file
    def save_data(self) -> None:
        os.makedirs("data", exist_ok=True)
        data = [{"name": p.name, "category": p.category, "price": p.price, "stock": p.stock}
            for p in self.products]
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
    
    #loading products from JSON file
    def load_data(self) -> None:
        if os.path.exists(self.data_file):
            with open(self.data_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                for d in data:
                    self.products.append(Product(d["name"], d["category"], d["price"], d["stock"]))