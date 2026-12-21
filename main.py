from order import Order
from orderbook import orderbook


# order1 = Order(101, "AAPL", "BUY", 150, 10)
# order2 = Order(102, "NVDIA", "SELL", 170, 20)
# order3 = Order(103,"AAPL", "SELL", 160, 9)
# book_1 = orderbook("AAPL")
# book_0 = orderbook("NVDIA")
# book_1.add_order(order1)
# book_0.add_order(order2)
# book_1.add_order(order3)
# book_1.display_orders()
# book_1.cancel(101)
# book_0.display_orders()
# book_1.display_orders()

print("\n--- TASK 4: PRICE-TIME PRIORITY TESTS ---")

book2 = orderbook("AAPL")

book2.add_order(Order(201, "AAPL", "BUY", 150, 10))
book2.add_order(Order(202, "AAPL", "BUY", 152, 20))
book2.add_order(Order(203, "AAPL", "SELL", 155, 10))
book2.add_order(Order(204, "AAPL", "SELL", 153, 20))

# Test 1: Best bid, ask and spread
assert book2.get_best_bid().price == 152
assert book2.get_best_ask().price == 153
assert book2.get_spread() == 1
print("Test 1: Passed")

# Test 2: Cancel best bid
book2.cancel(202)

assert book2.get_best_bid().price == 150
assert book2.get_spread() == 3
print("Test 2: Passed")

# Test 3: Cancel all sell orders
book2.cancel(203)
book2.cancel(204)

assert book2.get_best_ask() is None
assert book2.get_spread() is None
print("Test 3: Passed")

# Test 4: Price-Time Priority
book2.add_order(Order(205, "AAPL", "BUY", 150, 50))

assert book2.get_best_bid().order_id == 201
print("Test 4: Passed")

print("All Task 4 tests passed!")



