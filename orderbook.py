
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


    def get_best_bid(self):
    # Return highest-priced active BUY order
      if not self.buy_order:
          return None
      best_bid = None
      for item in self.buy_order:
        #   सुने, हेर है. So get best bidमा मैले best_ask is none गरेछु होइन? तर for, like, loop मा मैले best_ask is none or item price is greater than best_ask गरेछु। अब हैर, best_ask none भए चाहिँ of course सुरुमै condition, starting मा त none हुन्छ, जे भए पनि जितेन त none भए पछि. So जे गरे पनि none satisfied, none सुरुमा छ भने, none हुँदै माथिको मात्रै थोरै मात्रै value आयो भने पनि best_ask ले item को value लिई हाल्छ, provided that it is not cancelled. cancelled आयो भने त सबै like cancelled आयो भने जसरी पनि none नै हुन्थ्यो. तर त्यही भएर सुरु condition हाल्नु पर्यो कि. item price लाई best_ask सँग compare गरेर मिल्दैन के सुरुमा, किनकि best_ask त none हो. So none item price numerical number integer हो, so best_ask सँग compare गरेर मिल्दैन होइन. त्यही भएर none सँग compare गरेर मिल्दैन. सुरुमा best_ask is none हाल्ने भनेर condition हाल्नु पर्यो. त्योले चाहिँ अब none, directly best_ask ले item पाइदिन्छ. अब next iteration देखि चाहिँ item price र best_ask को value compare हुन्छ
          if (best_bid is None or item.price > best_bid.price) and item.status != "Cancelled":
              best_bid = item
      return best_bid



    def get_best_ask(self):
    # Return lowest-priced active SELL order
     if not self.sell_order:
         return None
     best_ask = None
     for item in self.sell_order:
        if (best_ask is None or item.price < best_ask.price) and item.status != "Cancelled":
            best_ask = item
     return best_ask


    def get_spread(self):
    # Return best ask price - best bid price
    # सो के भन्छ रहेछ न, लाइक अब बेस्ट आस्क प्राइस अथवा बेस्ट बिड, लाइक कुनै पनि बाय अर्डरमा कुनै पनि सबै क्यान्सल छ अथवा सेलिङ अर्डरमा सबै क्यान्सल छ भने हामीले स्प्रेडमा चाहिँ ननिकाल्छौँ। 
     best_ask = self.get_best_ask()
     best_bid = self.get_best_bid()
    #  अनि मैले चाहिँ होइन, लाइक यहाँ लाइक best ask price ले चाहिँ अब get best ask भन्ने त्यही class भित्रको लाइक method लाई invoke गर्ने हो नि त। सो मैले चाहिँ यहाँ self हाल्नु पर्छ भन्छ देखाइराछे के। अगाडि self डट गर्नु पर्छ भन्छ देखाइराछे। लाइक Python मा यो self डट किन गर्नु पर्यो? यही त्यही class को अर्को method अर्को method को भित्र युज गर्नु पर्यो अब। यो logic के हो? मैले सही गरिरहेको छैन। मैले चाहिँ guess गरेर गर्दै छु।
     if best_ask is None or best_bid is None:
        return None
     spread = best_ask.price - best_bid.price
     return spread

    
