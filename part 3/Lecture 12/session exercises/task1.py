class Product: 
    id=1
    def __init__(self,id,name,price,quantity):
        self.id = Product.id 
        Product.id +=1
        self.name = name 
        self.price = price 
        self.quantity = quantity

    def set_name(self,new_name): 
        self.name = new_name 

    def set_price(self,new_price): 
        self.price = new_price 

    def set_quantity(self,new_quantity): 
        self.quantity = new_quantity 

    def get_name(self): 
        return self.name 

    def get_price(self): 
        return self.price 

    def get_quantity(self): 
        return self.quantity 
    def get_id(self): 
        return self.id
class ShoppingCart: 
    id=1
    def __init__(self,products: list[Product] = []):
        self.cart = products.copy()
        self.total = 0 
        self.id=ShoppingCart.id
        ShoppingCart.id += 1
        if len(products) != 0:
            for product in products:  
                self.total += product.get_price() * product.get_quantity()
    def add_product(self,product: Product): 
        self.cart.append(product)
        self.total += product.get_price() * product.get_quantity()
    def __add__(self,other):
        self.newcart=ShoppingCart()
        if isinstance(other,ShoppingCart):
            for product in self.cart:
                self.newcart.add_product(product)
            for product in other.cart:
                self.newcart.add_product(product)
        else:
            ValueError("Need to be shopping cart")
        return self.newcart
    def __sub__(self,id):
        for product in self.cart:
            if product.id==id:
                self.cart.remove(product)
            else:
                pass
    def total_value(self):
        for product in self.cart:
            value=product.get_price()*product.get_quantity()
            total_value+=value
    def __eq__(self,other):
        return self.total_value()==other.total_value()
    def __gt__(self,other):
        return self.cart > other.cart
    def __len__(self):
        return len(self.cart)
    def __str__(self):
        result = f"""========== SHOPPING CART {self.id} =========\n"""
        for i in range(len(self.cart)): 
            p = f"{i+1}.{self.cart[i].get_name()} - ${self.cart[i].get_price()} x {self.cart[i].get_quantity()}\n"
            result += p 
        result += f"Total: ${self.total_value()}"
        return result 
Banana=Product(1,"Banana",12,4)
Apple=Product(2,"Apple",12,7)
Watermelon=Product(3,"Watermelon",12,1)
Tissue=Product(5,"Tissue",12,2)
Table=Product(6,"Table",120,1)
cart1=ShoppingCart([Banana,Apple,Watermelon])
cart2=ShoppingCart([Banana,Apple,Table])
print(cart1)
        