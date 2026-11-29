

def priceRangeFilter(pricesItemslist,budgetUpper,budgetLower):
    # this counts how many items/prices are in the list
    listcount = (len(pricesItemslist))//2
    listSpotFinder=-1
    # this is the begining of the for loop it uses the list count from before to know how many times it should run
    for count in range(listcount):
        listSpotFinder=listSpotFinder+2
        #this finds the spot in the list where a price should be
        price=(pricesItemslist[listSpotFinder])
        #this finds that spot
        if price > budgetUpper or price < budgetLower:
            #this is what looks at if the price is in range or not
            pricePlacement = listSpotFinder
            itemPlacement = listSpotFinder-1
            #this difines where the price and item that needs to be removed are 
            pricesItemslist.pop(pricePlacement)
            pricesItemslist.pop(itemPlacement)
            #this removes the price and item
            listSpotFinder=listSpotFinder-2
            #this resets the list spot finder to account for the two things that were just removed from the list 

def organizePrices(pricesItemslist,organizedPricesList):
    organizedSpotFinder=-1
    listSpotFinder=1
    newListCount= len(pricesItemslist)//2
    newListCount=newListCount-1
    organizedPricesList.insert(0,pricesItemslist[0])
    organizedPricesList.insert(1,pricesItemslist[1])
    for count in range(newListCount):
        listSpotFinder=listSpotFinder+2
        organizedSpotFinder=1
        while organizedSpotFinder < len(organizedPricesList):

            if pricesItemslist[listSpotFinder] >= organizedPricesList[organizedSpotFinder]:
                organizedSpotFinder = organizedSpotFinder + 2

            else: 
                break 
            nameListSpotFinder=listSpotFinder-1
            organizedNameSpotFinder=organizedSpotFinder-1


        organizedPricesList.insert(organizedNameSpotFinder,pricesItemslist[nameListSpotFinder])
        organizedPricesList.insert(organizedSpotFinder,pricesItemslist[listSpotFinder])



pricesItemslist = ["dell",23,"asus",23,"hp",53,"ROG",32]
budgetUpper= 100  
budgetLower= 0 

priceRangeFilter(pricesItemslist,budgetUpper,budgetLower)


 

organizedPricesList=[]



    
    
organizePrices(pricesItemslist,organizedPricesList)

for x in organizedPricesList:
  print(x)
