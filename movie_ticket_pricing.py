age=int(input("enter the age"))
day=input("enter the day")
normalticketprice=200
price=0
if age<=5:
    price=0
    print("free ticket")
elif age>=5 and age<=12:
    price=normalticketprice/2
    print("50%discount-",price)
elif age>=13 and age<=59:
    price=normalticketprice
    print("normalprice-",price)
elif age>=60:
    price=normalticketprice-normalticketprice*30/100
    print("30%dicount-",price)
if day=="wednesday":
   price=price-price*20/100
   print("wednesdaydiscount-",price)
print("finalticketprice-",price)