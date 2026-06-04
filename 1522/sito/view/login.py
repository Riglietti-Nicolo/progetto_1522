from django.shortcuts import render, redirect
from ..models import Utente
#from django.contrib.auth.hashers import make_password #, check_password
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User

def check_data(utente):
    valid = all(utente.values())
    return valid


def registrazione_view(request):
    
    mode = request.GET.get("mode", "login") #register valore di default
    registrazione = (mode == "register")
    print(registrazione)

    if request.method == "POST":
        if registrazione:
            telefono = request.POST.get("telefono")
            password = request.POST.get("password")

            utente = {
                "cognome": request.POST.get("cognome"),
                "nome": request.POST.get("nome"),
                "eta": request.POST.get("eta"),
                "regione": request.POST.get("regione"),
                "mail": request.POST.get("mail"),
                "telefono": telefono,
            }
            
            valid = check_data(utente)

            if valid: 

                user = User.objects.create_user(
                    username=telefono,
                    password=password
                )

                utente_db = Utente(
                    user = user,
                    cognome = utente["cognome"],
                    nome = utente["nome"],
                    eta = utente["eta"],
                    regione = utente["regione"],
                    mail = utente["mail"],
                    # telefono = utente["telefono"],
                    # password = hash_pass,
                )
                utente_db.save()

                login(request, user)

                return redirect("area_privata")

                print("l'utente salvato correttamente nel DB")
            else: 
                print("CAMPI DEL FORM VUOTI")

        elif mode == "login": 

            utente = {
                "telefono": request.POST.get("telefono"),
                "password": request.POST.get("password")
            }

            user = authenticate(username=utente["telefono"], password = utente["password"])

            print(user)
            if user is not None:
                login(request, user)

                if hasattr(user, "operatore"):
                    return redirect("area_operatore")
                else: 
                    return redirect("area_privata")
            else:
                print("CREDENZIALI NON VALIDE")
        
    return render(request, "login.html", {
        "registrazione": registrazione,
        "eta_choices": Utente.ETA,
        "regioni_choices": Utente.REGIONI
    })