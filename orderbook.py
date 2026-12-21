
class orderbook:
    def __init__(self, symbol):
        self.symbol = symbol
        self.buy_order = []
        self.sell_order = []
        


    def add_order(self, order):
        if order.side == "BUY":
            self.buy_order.append(order)
        else:
            self.sell_order.append(order)

    def cancel(self, order_id):
        for items in self.buy_order:
            if items.order_id == order_id:
                items.cancel()
                return
        for items in self.sell_order:
            if items.order_id == order_id:
                items.cancel()
                return

    def display_orders(self):
        print("BUY ORDER:\n")
        for items in self.buy_order:
            items.display()
            print("\n")
        print("SELL ORDER: \n")
        for items in self.sell_order:
            items.display()
            print("\n")
    
