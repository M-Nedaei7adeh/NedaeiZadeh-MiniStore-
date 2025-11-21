#MOHAMMAD.NEDAEIZADEH
#PRODUCT CLASS TO SHOW AND MANAGE INFORMATION FOR EACH PRODUCT IN THE STORE

class Product:
    def __init__(self, name: str, category: str, price: float, stock: int):
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock
#SHOW PRODUCT WHEN PRINTING
    def __str__(self) -> str:
        return f"{self.name} ({self.category}) - ${self.price:.2f} (stock: {self.stock})"

