duration_in_seconds= int (input("put duration: "))
hours = duration_in_seconds // 3600
rest =  duration_in_seconds % 3600
minutes = rest // 60 
seconds= rest % 60
print (f"{hours} h {minutes:02 d} min {seconds: 02 d} s")
