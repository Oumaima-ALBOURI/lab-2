chaine =input("donner un mot ou une phase ")
print("la langeur ",len(chaine))
print( "Version en majuscules : ",chaine.upper())
print("Version en minuscules",chaine.lower())
inverse  =chaine[::-1]
print("L'inverse : ",inverse)
if chaine == inverse:
    print("la chaîne est un palindrome")
    