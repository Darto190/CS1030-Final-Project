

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
    #this marks where the function should start in the list 
    newListCount= len(pricesItemslist)//2
    newListCount=newListCount-1
    #this calculates ho many times the program should run it subtracts one becase the first one gets added before the loop starts 
    organizedPricesList.insert(0,pricesItemslist[0])
    organizedPricesList.insert(1,pricesItemslist[1])
    #this inserts the first item so that the program has a place to start
    for count in range(newListCount):
        listSpotFinder=listSpotFinder+2
        #this locates the next spot in the list where a price is 
        organizedSpotFinder=1
        # this difines the starting position of the organized list it needs to be inside the for loop so that the next
        # time the loop starts it starts at the beginig of the organized list rather then where it last left off
        while organizedSpotFinder < len(organizedPricesList):
            # this is the while loop inside of the for loop it compars a spot in the unorganized list with the organized list and if the  
            # number from the unorganized list in greater than the number from the organized list it goes to the next spot where a price is
            if pricesItemslist[listSpotFinder] >= organizedPricesList[organizedSpotFinder]:
                organizedSpotFinder = organizedSpotFinder + 2

            else: 
                break 
        nameListSpotFinder=listSpotFinder-1
        organizedNameSpotFinder=organizedSpotFinder-1
            #this finds the spot where the name and price needs to be inserted 

        organizedPricesList.insert(organizedNameSpotFinder,pricesItemslist[nameListSpotFinder])
        organizedPricesList.insert(organizedSpotFinder,pricesItemslist[listSpotFinder])
        #this inserts the name and price 



def outputList(organizedPricesList):
    pricePlacement=1
    itemPlacement=0
    #this marks where the function should start in the list
    for count in range(len((organizedPricesList))//2):
     #this calculates ho many times the program should run
     print(organizedPricesList[itemPlacement],' ',organizedPricesList[pricePlacement])
    #this prints the formated output
     pricePlacement=pricePlacement+2
     itemPlacement=itemPlacement+2
    #this moves to the next spot in the list 



pricesItemslist = []
budgetUpper= int(input("Enter your uppper budget: "))  
budgetLower= int(input("Enter your lower budget: "))  
userContinueChoice = "y"
while userContinueChoice == "y":
    pricesItemslist.append(input("Enter your items name: "))
    pricesItemslist.append(int(input("Enter your items price: ")))
    userContinueChoice= input("would you like to add another item y/n:")

organizedPricesList=[]

priceRangeFilter(pricesItemslist,budgetUpper,budgetLower)

organizePrices(pricesItemslist,organizedPricesList)

outputList(organizedPricesList)


    





