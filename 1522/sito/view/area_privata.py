from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from ..models import Ticket, Utente, Operatore, Risposte

@login_required

def area_privata(request):

    ticket = Ticket.objects.filter(utente__user=request.user)

    
    utente = request.user.utente


    tickets = Ticket.objects.all()
    mostra_form = request.GET.get("rispondi")
    ticket_selezionato = None

    risposta_operatore = "Nesuna risposta" 
    form_risposta =  False
   
    print(mostra_form)

    if mostra_form == "1":
        print("ookkkkkkk")
        form_risposta= True

        risposta_operatore = request.GET.get("risposta_operatore")
        print(risposta_operatore)
    

    ticket_id = request.GET.get("ticket_id")

    if ticket_id:
        try:
            ticket_selezionato = Ticket.objects.get(id=int(ticket_id))
        except ValueError:
            ticket_selezionato = None

    # stato = request.GET.get(id=ticket.id)


    # print(stato)
    # tickets = Ticket.objects.all()
    # ticket = ticket.filter(stato=)

    if request.method == "POST":

        azione = request.POST.get("btn-azione")

        # print("azione: ", azione, ticket_id)


        
        if azione == "invia_ticket":
            form_ticket = {
                "tipo_violenza": request.POST.get("tipo_violenza"),
                "descrizione": request.POST.get("descrizione")
            }


            ticket_db = Ticket (
                tipo_violenza = form_ticket["tipo_violenza"],
                descrizione = form_ticket["descrizione"],
                utente = utente
            )

            ticket_db.save()
            print("SAVE")
            print(form_ticket["tipo_violenza"])

            return redirect(f"/area_privata/?stato=visualizza&ticket_id={ticket_id}&rispondi=1")
        
        elif azione == "rispondi":
            print("rispondi")
            form_risposta = True
            print(form_risposta)
            
            risposta = Risposte.objects.filter(ticket_id = ticket_id).order_by("data", "orario").last()
            # risposta limit 1
            # print("risposta: ", risposta.risposta)

            try:
                risposta_operatore = risposta.risposta
            except AttributeError:
                risposta_operatore = "Nessuna risposta"

            return redirect(f"/area_privata/?stato=visualizza&ticket_id={ticket_id}")

        elif azione == "invia_risposta":
            
            # ticket_id = request.POST.get("ticket_id")
            risposta_txt = request.POST.get("txta_risposta")

            ticket = Ticket.objects.get(id=ticket_id)
            utente = request.user.utente
            operatore = ticket.operatore


            print(ticket, operatore, utente)

            if not risposta_txt.strip():
                print("stringa vuota")
            else: 
                risposta_db = Risposte (
                    risposta = risposta_txt,
                    ticket = ticket,
                    operatore = operatore,
                    utente = utente
                )
                
                risposta_db.save()
            


            return redirect(f"/area_privata/?stato=visualizza&ticket_id={ticket_id}&rispondi=1&risposta_operatore={risposta_operatore}")
        # return redirect(f"/area_privata/?stato=visualizza&ticket_id={ticket_id}&rispondi=1")

    return render(request, 'area_privata.html', {
        "ticket": ticket,
        "tipi_violenza": Ticket.TIPI_VIOLENZA,
        "stati": Ticket.STATI,
        "ticket_selezionato": ticket_selezionato,
        "form_risposta": form_risposta,
        "risposta_operatore": risposta_operatore
    })

