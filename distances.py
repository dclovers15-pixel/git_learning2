import sys
print ("hello my name is", sys.argv[1])

distances = {
    "voyage 1" : "163",
    "voyage 2" : "138",
    "voyage 3" : "80",
    "new horizon" : "58",
    "pioner" : "48"
}

def main():
    while True : 
        
        spacecraft = input("enter ur spacecraft? ")
       
        if spacecraft in distances :
           break
        else :
          print ("plz try giving a name of a spacecraft ")
   
    au = float(distances[spacecraft])
    m = convert(au)
    print (f"ur spacecraft : {spacecraft}")
    print (f"its distance in m : {round(m)}")
       
def convert(au):
    return au * 149597870700

main()