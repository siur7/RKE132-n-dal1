#tehke nii, et programm küsiks kasutajalt mitte ainult eesnime, vaid ka perekonnanime ning tervitaks teda kogu nimepidi.

#Algus
#Küsi kasutajalt eesnimi
#Salvesta eesnimi muutujasse first_name
#Küsi kasutajalt perekonnanimi
#Salvesta perekonnanimi muutujasse last_name
#Väljastab tervitust: "Hello, <eesnimi> <perekonnanimi>!"
#Lõpp

first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")


#f-string
print(f"Hello, {first_name} {last_name}!")