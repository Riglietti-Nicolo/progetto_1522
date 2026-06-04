from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Utente(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    cognome = models.CharField(max_length=50)
    nome = models.CharField(max_length=50)
    ETA = [
        ("<18", "<18"),
        ("18-29", "18-29"),
        ("30-49", "30-49"),
        ("50-70", "50-70"),
        ("+70", "+70")
    ]

    REGIONI = [
        ("Valle d'Aosta", "Valle d'Aosta"),
        ("Piemonte", "Piemonte"),
        ("Liguria", "Liguria"),
        ("Lombardia", "Lombdardia"),
        ("Trentino-Alto Adige", "Trentino-Alto Adige"),
        ("veneto", "Veneto"),
        ("Friuli-Venezia Giulia", "Friuli-Venezia Giulia"),
        ("Emilia-Romagna", "Emilia-Romagna"),
        ("Toscana", "Toscana"),
        ("Umbria", "Umbria"),
        ("Marche", "Marche"),
        ("Lazio", "Lazio"),
        ("Abruzzo", "Abruzzo"),
        ("Molise", "Molise"),
        ("Campagna", "Campagna"),
        ("Puglia", "Puglia"),
        ("Basilicata", "Basilicata"),
        ("Calabria", "Calabria"),
        ("Sicilia", "Sicilia"),
        ("Sardegna", "Sardegna")
    ]
    eta = models.CharField(max_length=10, choices=ETA)
    regione = models.CharField(max_length=50, choices=REGIONI)
    mail = models.EmailField(max_length=100)
    telefono = models.CharField(max_length=15)
    data_iscrizione = models.DateField(auto_now_add=True)
    # password = models.CharField(max_length=200) 


class Operatore(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    specializzazione = models.CharField(max_length=20)
    GIORNI = [
        ("Lunedì", "Lunedì"),
        ("Martedì", "Martedì"),
        ("Mercoledì", "Mercoledì"),
        ("Giovedì", "Giovedì"),
        ("Venerdì", "Venerdì")
    ]
    giorni_disponibilita = models.CharField(max_length=20, choices=GIORNI)
    orario_inizio = models.TimeField()
    orario_fine = models.TimeField()

class Ticket(models.Model):
    id = models.BigAutoField(primary_key=True)
    data = models.DateField(auto_now_add=True)
    orario = models.TimeField(auto_now_add=True)

    TIPI_VIOLENZA = [
        ("Violenza domestica / familiare", "Violenza domestica / familiare"),
        ("stalking e persecuzione", "stalking e persecuzione"),
        ("Violenza sessuale o molestie", "Violenza sessuale o molestie"),
        ("Violenza psicologica", "Violenza psicologica"),
        ("Violenza economica", "violenza economica"),
        ("Violenza digitale", "Violenza digitale"),
        ("Violenza su minori", "Violenza su minori"),
        ("Altro", "Altro")
    ]

    STATI = [
        ("aperto", "Aperto"),
        ("in_gestione", "In gestione"),
        ("chiuso", "Chiuso")
    ]

    ETA = [
        ("<18", "<18"),
        ("18-29", "18-29"),
        ("30-49", "30-49"),
        ("50-70", "50-70"),
        ("oltre 70", "oltre 70")
    ]

    REGIONI = [
        ("Valle d'Aosta", "Valle d'Aosta"),
        ("Piemonte", "Piemonte"),
        ("Liguria", "Liguria"),
        ("Lombardia", "Lombdardia"),
        ("Trentino-Alto Adige", "Trentino-Alto Adige"),
        ("veneto", "Veneto"),
        ("Friuli-Venezia Giulia", "Friuli-Venezia Giulia"),
        ("Emilia-Romagna", "Emilia-Romagna"),
        ("Toscana", "Toscana"),
        ("Umbria", "Umbria"),
        ("Marche", "Marche"),
        ("Lazio", "Lazio"),
        ("Abruzzo", "Abruzzo"),
        ("Molise", "Molise"),
        ("Campagna", "Campagna"),
        ("Puglia", "Puglia"),
        ("Basilicata", "Basilicata"),
        ("Calabria", "Calabria"),
        ("Sicilia", "Sicilia"),
        ("Sardegna", "Sardegna")
    ]


    nome = models.CharField(max_length=50, blank=True, default="")
    cognome = models.CharField(max_length=50, blank=True, default="")
    email = models.CharField(max_length=50, blank=True, default="")
    telefono = models.CharField(max_length=50, blank=True, default="",)
    eta = models.CharField(max_length=10, blank=True, default="", choices=ETA)
    regione = models.CharField(max_length=50, blank=True, default="", choices=REGIONI)

    categoria = models.CharField(max_length=40, blank=True, default="", choices=TIPI_VIOLENZA)
    relazione = models.CharField(max_length=50,blank=True ,default="")
    urgenza = models.CharField(max_length=50,blank=True ,default="")

    oggetto = models.CharField(max_length=50, blank=True, default="",)
    messaggio = models.CharField(max_length=1000, blank=True, default="",)
    stato = models.CharField(max_length=20, choices=STATI, default="aperto")

# class Ticket(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     data = models.DateField(auto_now_add=True)
#     orario = models.TimeField(auto_now_add=True)
#     TIPI_VIOLENZA = [
#         ("Fisica", "Fisica"),
#         ("Psicologia", "Psicologia"),
#         ("stalking", "stalking")
#     ]

#     STATI = [
#         ("aperto", "Aperto"),
#         ("in_gestione", "In gestione"),
#         ("chiuso", "Chiuso")
#     ]

#     tipo_violenza = models.CharField(max_length=20, choices=TIPI_VIOLENZA)
#     stato = models.CharField(max_length=20, choices=STATI, default="aperto")
#     descrizione = models.TextField()
#     utente = models.ForeignKey(
#         Utente,
#         on_delete=models.CASCADE
#     )

#     operatore = models.ForeignKey(
#         Operatore,
#         on_delete=models.SET_NULL,
#         null=True,  # inizialmente nessuno
#         blank=True,
#         related_name="ticket_assegnati"
#     )
    
#     def __str__(self):
#         return f"Ticket #{self.id} - {self.tipo_violenza} - {self.stato}"


class Azione(models.Model):
    id = models.BigAutoField(primary_key=True)
    utente = models.ForeignKey(
        Utente,
        on_delete=models.CASCADE
    )

    ticket = models.ForeignKey(
        Ticket,
        on_delete=models.CASCADE
    )

    operatore = models.ForeignKey(
        Operatore,
        on_delete=models.CASCADE
    )

class Risposte(models.Model):
    id = models.BigAutoField(primary_key=True)
    data = models.DateField(auto_now_add=True)
    orario = models.TimeField(auto_now_add=True)

    risposta = models.TextField()

    ticket = models.ForeignKey(
        Ticket,
        on_delete=models.CASCADE
    )

    operatore = models.ForeignKey(
        Operatore,
        null=True,
        blank=True,
        on_delete=models.CASCADE
    )

    utente = models.ForeignKey(
        Utente,
        null=True,
        blank=True,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f"id: {self.id} - Risposta: {self.risposta} "



    

    