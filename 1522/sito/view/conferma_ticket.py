from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
from ..models import Ticket


def conferma_ticket(request, ticket):

    ticket_obj = get_object_or_404(Ticket, id=ticket)

    return render(request, "conferma_ticket.html", {
        "id": ticket_obj.id,
        "email": ticket_obj.email,
        "oggetto": ticket_obj.oggetto,
        "urgenza": ticket_obj.urgenza,
        "data": ticket_obj.data,
        "telefono": ticket_obj.telefono
    })




