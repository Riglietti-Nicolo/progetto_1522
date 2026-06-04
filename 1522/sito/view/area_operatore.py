from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from ..models import Ticket, Utente, Risposte


@login_required

def area_operatore(request):

    if not hasattr (request.user, "operatore"): #operatore
        return render(request, "area_privata.html")
    

    stato = request.GET.get("stato")
    

    tickets_a = Ticket.objects.filter(stato="aperto")
    tickets_i = Ticket.objects.filter(stato="in_gestione")
    tickets_c = Ticket.objects.filter(stato="chiuso")

    
    
    tickets = Ticket.objects.all()

    stato = request.GET.get("stato")
    
    if stato and stato != "tutti":
        tickets = tickets.filter(stato=stato)

    # visualizza_tickets = tickets



    ordine = request.GET.get("ordine")

    if ordine == "data_asc":
        tickets = tickets.order_by("-data", "-orario")  
    elif ordine == "data_desc":
        tickets = tickets.order_by("data", "orario")     
    elif ordine == "urgenza_asc":
        tickets = tickets.order_by("-urgenza")          
    elif ordine == "urgenza_desc":
        tickets = tickets.order_by("urgenza") 


    if request.method == "POST":
        ticket_id = request.POST.get("ticket_id")
        btn_azione = request.POST.get("btn_azione")

        if btn_azione == "accetta":
            if ticket_id:
                ticket = Ticket.objects.get(id=ticket_id)

                ticket.stato = "in_gestione"

                ticket.operatore = request.user.operatore

                ticket.save()

                return redirect("area_operatore")
            
        elif btn_azione == "rispondi":
            print("apertura form")

        elif btn_azione == "chiudi":
            print(ticket_id)
            if ticket_id:
                ticket = Ticket.objects.get(id=ticket_id)
                print(ticket)

                ticket.stato = "chiuso"

                ticket.operatore = request.user.operatore

                ticket.save()

                return redirect("area_operatore")

            return redirect("area_operatore")

            

    return render(request, "area_operatore.html", {

        "stato": stato,
        "tickets": tickets,
        "n_ticket_aperti": tickets_a.count(),
        "n_ticket_in_carico": tickets_i.count(),
        "n_ticket_chiusi": tickets_c.count(),
        "n_tutti": tickets_a.count() + tickets_i.count() + tickets_c.count(),
        "ordine": ordine
    })