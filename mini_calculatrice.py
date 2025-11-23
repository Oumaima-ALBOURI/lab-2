Res =True 
while Res == True :
    x=float(input("Entez le nombre que vous souhaitez calculer ! "))
    y=float(input("Entez le nombre que vous souhaitez calculer ! "))
    choix= int (input("menu d'operations :\n  1) l'addition (+)\n  2) la soustraction (-)\n  3) la multiplication (*) \n  4) la division (/) \n  5) quite \n   choisi le numero d'operation : " ))
    if choix ==1 :
        print(float(x+y))
    elif choix==2 : 
        print(float(x-y))
    elif choix==3  :
        print(float(x*y))
    elif choix==4  :
        print(float(x/y))
    else :
        break
    Res=bool(input("Voulez-vous effectuer le calcul d'autres nombres? si oui (1) ,si non (0)"))