from django.shortcuts import render, redirect
from ..models import Ticket
# from conferma_ticket import conferma_ticket


def get_vals(request, name):
    return request.POST.get(name) 

def invia_ticket(request):

    if request.method == "POST":

        ticket = {
            "nome": get_vals(request, "nome"),
            "cognome": get_vals(request, "cognome"),
            "email": get_vals(request, "email"),
            "telefono": get_vals(request,"telefono"),
            "eta": get_vals(request,"fascia_eta"),
            "regione": get_vals(request, "regione"),
            "categoria": get_vals(request, "categoria"),
            "relazione": get_vals(request, "relazione"),
            "urgenza": get_vals(request, "urgenza"),
            "oggetto": get_vals(request, "oggetto"),
            "messaggio": get_vals(request, "messaggio"),
        }

        ticket_db = Ticket (
            nome = ticket["nome"],
            cognome = ticket["cognome"],
            email = ticket["email"],
            telefono = ticket["telefono"],
            eta = ticket["eta"],
            regione = ticket["regione"],
            categoria = ticket["categoria"],
            relazione = ticket["relazione"],
            urgenza = ticket["urgenza"],
            oggetto = ticket["oggetto"],
            messaggio = ticket["messaggio"],
            
        )

        ticket_db.save()

        #  print("ticket: #", ticket_db.id)

        return redirect("conferma_ticket", ticket = ticket_db.id)



    return render(request, "invia_ticket.html", {
        "regioni": Ticket.REGIONI,
        "eta": Ticket.ETA,
        "tipi_violenza": Ticket.TIPI_VIOLENZA
    })