

def priceRangeFilter(pricesItemslist,budgetUpper,budgetLower):
    listcount = (len(pricesItemslist))//2
    listSpotFinder=-1
    for count in range(listcount):
        listSpotFinder=listSpotFinder+2
        spotInList=(pricesItemslist[listSpotFinder])
        if spotInList > budgetUpper or spotInList < budgetLower:
            pricePlacement = listSpotFinder
            itemPlacement = listSpotFinder-1
            pricesItemslist.pop(pricePlacement)
            pricesItemslist.pop(itemPlacement)
            listSpotFinder=listSpotFinder-2

pricesItemslist = ["dell",1,"asus",2,"hp",3,"ROG",4]
budgetUpper= 100  
budgetLower= 0 

priceRangeFilter(pricesItemslist,budgetUpper,budgetLower)


 
for x in pricesItemslist:
  print(x)
