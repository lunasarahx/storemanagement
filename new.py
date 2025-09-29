#store Management System
def login():
    ud=input("enter user id to login into the shopping app:")
    ps=input("enter your password to login into the shopping app:")
    if ud=="sarah123" and ps=="12345":
        mainscreen()
    else:
        print("please try again!Incorrect id and password")
        exit(0)
def mainscreen():
    print()
    print("***********************************")
    print("Welcome to Store Management System")
    print("***********************************")
    print()
    print("1-Add an item")
    print("2-Remove an item")
    print("3-Edit specifics of an item")
    print("4-List all items")
    print("5-Purchase")
    print("6-Checkout")
    print("7-Quit")
    print("8-Search for an item")
    print("9-Customer Care")
    print()

    choice=int(input("Choose a number: "))
    if choice==1:
        additem()
    if choice==2:
        removeitem()
    if choice==3:
        edititem()
    if choice==4:
        listitems()
    if choice==5:
        purchaseitem()
    if choice==6:
        checkout()
    if choice==7:
        exit(0)
    if choice==8:
        searchitem()
    if choice==9:
        customercare()
dict1={}

def additem():
    n=int(input("enter no of items you want: "))
    for i in range(1,n+1):
        p_no = int(input("Enter item number: "))
        p_pr = float(input("Enter item price: "))
        p_desc = (input("Enter item description: "))
        p_stock = int(input("Enter item stock: "))
        dict1[i]=["item no:",p_no," item description:",p_desc," item price:",p_pr," item stock:",p_stock]
    mainscreen()

def removeitem():
    m=int(input("enter item number:"))
    if(m in dict1.keys()):
        are_you_sure = input("Are you sure you want to remove that item(y/n)? ")
        if(are_you_sure=="y" or are_you_sure=="Y"):
            del dict1[m]
            print("Item successfully removed!")
        print()
    else:
        print("Sorry, we don't have such an item!")
    print()
    mainscreen()

def edititem():
       print()
       m=int(input("enter item number you want to change:"))
       if(m in dict1.keys()):
            p_no = int(input("Enter item number: "))
            p_pr = float(input("Enter item price: "))
            p_desc = input("Enter item description: ")
            p_stock = int(input("Enter item stock: "))
            dict2={m:["item no:",p_no," item description:",p_desc," item price:",p_pr," item stock:",p_stock]}
            dict1.update(dict2)
            print("Item successfully edited!")
                 
       else:
            print("That item does not exist, to add an item use 1")
       print()
       mainscreen()


def listitems():
    print("the items you have in your cart:")
    for i in dict1:
        print(i,dict1[i],sep=":")
        print()      
    mainscreen()

def purchaseitem():
    print()
    totalcost=0
    tax=0.12
    m=int(input("enter item number:"))
    if(m in dict1.keys()):
           print("pls enter the details of the item you want to purchase:")
           p_pr=dict1[m][5]
           p_pr+=tax*p_pr
           print("your total cost for the particular item is inc 12% tax is:","$",p_pr)
    else:
        print("Sorry! We don't have that item in stock!")
    mainscreen()

def checkout():
    print()
    totalcost=0
    tax=0.12
    length=len(dict1)
    n1=int(input("enter the number of items you have in your cart:"))
    if n1==length: 
        for i in range(1,n1+1):
            p_pr=dict1[i][5]
            p_pr+=tax*p_pr
            totalcost+=p_pr
        print("your total cost inc 12% tax is:","$",totalcost)
    else:
        print("sorry your number is out of range!")
        print("continue shopping!!")
    mainscreen()

def searchitem():
    print()
    m=int(input("enter item number you want to search:"))
    if(m in dict1.keys()):  
        print("item is found",dict1[m])
    else:
        print("item not found")
    mainscreen()
    

def customercare():
    print("need help?")
    print("pls free to contact our costumer care number that is 000914325")
    print("for comments and suggestions:follow us on:")
    print("instagram:fashioncart@@:")
    print("facebook:fashioncart@@:)")
    print("gmail:fashioncart@gmail.com")
    mainscreen()
    
login()    

        
    


    



     
        

    
    
    
        


    
