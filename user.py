#mohammad nedaeizadeh
#CUSTOMER CLASS TO MANAGE USERS AND STORE THEIR PURCHASE HISTORY

import json
import os
from cart import Cart

class Customer:
    def __init__(self, username: str):
        self.username = username
        self.history_file = "data/history.json"

#customer settlement and recording purchases in history
    def checkout(self, cart: Cart):
        total = cart.total_price()
        print(f"\nfinal Checkout for {self.username}: ${total:.2f}")
        print("thank you for shopping with us!")
        self.save_purchase(cart)
        cart.items.clear()

#SAVE PURCHASES IN JSON FILE
    def save_purchase(self, cart: Cart):
        os.makedirs("data", exist_ok=True)
        purchase = {"customer": self.username,
            "items": [{"name": i.product.name, "quantity": i.quantity, "price": i.product.price}
                for i in cart.items],
            "total": cart.total_price(),}
        history = []
        if os.path.exists(self.history_file):
            with open(self.history_file, "r", encoding="utf-8") as f:
                history = json.load(f)
        history.append(purchase)
        with open(self.history_file, "w", encoding="utf-8") as f:
            json.dump(history, f, indent=4)
