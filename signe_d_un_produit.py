num1 = int(input("first number: "))
num2 = int (input("secound number: "))
if num1==0 or num2==0:
    print (" null")
elif (num1 >0 and num2 <0 or num1 <0 and num2 >0):
    print ("Negative product")
else:
    print ("Positive product")
