class Product:
    def __init__(self, id, name, price, quantity):
        self.id = id
        self.name = name
        self.price = price
        self.quantity = quantity

class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, id):
        for product in self.products:
            if product.id == id:
                self.products.remove(product)
                return

    def update_product(self, id, name=None, price=None, quantity=None):
        for product in self.products:
            if product.id == id:
                if name:
                    product.name = name
                if price:
                    product.price = price
                if quantity:
                    product.quantity = quantity
                return

    def get_product(self, id):
        for product in self.products:
            if product.id == id:
                return product

    def get_all_products(self):
        return self.products

class Database:
    def __init__(self):
        self.inventory = Inventory()

    def create_table(self):
        pass

    def insert(self, product):
        self.inventory.add_product(product)

    def delete(self, id):
        self.inventory.remove_product(id)

    def update(self, id, name=None, price=None, quantity=None):
        self.inventory.update_product(id, name, price, quantity)

    def select(self, id):
        return self.inventory.get_product(id)

    def select_all(self):
        return self.inventory.get_all_products()

db = Database()
db.insert(Product(1, "Apple", 10.99, 100))
db.insert(Product(2, "Banana", 0.99, 50))
db.insert(Product(3, "Orange", 1.99, 200))

print(db.select(1).name)
print(db.select(2).price)
print(db.select(3).quantity)

db.update(1, price=9.99)
print(db.select(1).price)

db.delete(2)
print(len(db.select_all()))

for product in db.select_all():
    print(product.id, product.name, product.price, product.quantity)