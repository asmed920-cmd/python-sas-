item=  input("slect item :")
price= float(input(" enter the price of the item:"))
quantity= int (input(" add quantity:"))
discount_in_percentage = int(input(" discount in percentage :"))
total = price * quantity
discount_in_percentage = total * 10 / 100
price_to_pay = total - discount_in_percentage
print(f"total: {total}dh")
print (f"discount is: {discount_in_percentage}DH")
print(f"the price to pay is: { price_to_pay} DH")
