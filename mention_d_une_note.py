grade = float (input ("Grade: "))
if grade <0 or grade >20:
    print ("Invalid notes")
elif grade >=16:
    print ("Very good")
elif grade >=14:
    print ("Well")
elif grade >=12:
    print ("pretty good")
elif grade >=10:
    print ("fair")
elif grade <10:
    print ("not admitted")