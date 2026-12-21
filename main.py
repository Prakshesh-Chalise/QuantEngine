from order import Order
from orderbook import orderbook


order1 = Order(101, "AAPL", "BUY", 150, 10)
order2 = Order(102, "NVDIA", "SELL", 170, 20)
order3 = Order(103,"AAPL", "SELL", 160, 9)
book_1 = orderbook("AAPL")
book_2 = orderbook("NVDIA")
book_1.add_order(order1)
book_2.add_order(order2)
book_1.add_order(order3)
book_1.display_orders()
book_1.cancel(101)
book_2.display_orders()
book_1.display_orders()



