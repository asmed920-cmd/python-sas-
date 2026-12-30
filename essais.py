n = 1
total=0
for n in range (1,4):
    total = total + n
    print ("total:", total, "n",n )
for i in range (1,11):
    if i ==4:
        continue
    if i ==9:
        break
    print (i)

while True:
    word  = input ("enter a word: ")
    if word == "stop":
        break
    else:
        print ("enter a word!")
    
