temperature= float(input("Entez la valeur de temperature en Celsuis (°C) "))
F= temperature* (9/5) +32 
K= temperature + 273.15
choix = int(input("  1): en Celsius \n 2): en Fahrenheit \n 3): en Kelvin \n  4) toutes les conversion \n choisi le numero de conversion : "))
if choix ==1 :
    print(temperature,"°C")
elif choix == 2: 
    print(F,"°F")
elif choix == 3 :
    print(K,"°K")
else :
    print(f"{temperature}°C = {F}°F = {K}K")