StockPrices ={
    "AAPL" : 180,
    "TASLA" : 250,
    "REALINCE" :390,
    "TATA" : 200,
}
print("Stock Name and Prices :-" ,StockPrices)
StockQuantity = {
    "AAPL" :1,
    "TASLA" : 2,
    "REALINCE" : 3,
    "TATA" : 8,
}
print("Stocks ki quantity :-",StockQuantity)
def calculate_portfolio(prices, quantity):
 total = 0
  

 for stock , qty in StockQuantity.items():
    if stock in StockPrices:
        cost = StockPrices[stock]* qty
        total += cost
        print(f"{stock}:{qty} x {StockPrices[stock]} = {cost}")
    else:
        print(f"{stock} is not in stock prices")
 return total
def save_to_txt(total,fileName="Portfolio_summary.txt"):
   with open(fileName , "w")as f:
      f.write("Stock Portfolio Summary\n")
      f.write("___________________________\n")
      f.write(f"total Investment:{total}\n")
      print(f"Result saved to {fileName}")

total_investment = calculate_portfolio(StockPrices,StockQuantity)
print("Total Investment",total_investment)
save_to_txt(total_investment)
   
