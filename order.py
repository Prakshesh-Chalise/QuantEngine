class Order:
    def __init__(self, order_id, symbol, side, price, quantity):
        self.order_id = order_id
        self.symbol = symbol
        self.side = side
        self.price = price
        self.quantity = quantity
        self.status = "OPEN"
        pass


    def get_value(self):
        return self.price * self.quantity
        pass

    def cancel(self):
        self.status = "Cancelled"
        pass

    def display(self):
        print(self.order_id)
        print(self.symbol)
        print(self.side)
        print(self.price)
        print(self.quantity)
        print(self.status)
        pass
    
