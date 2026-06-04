"""
URL configuration for sito_edcivica project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# from django.contrib import admin
from django.urls import path
from .views import il_1522
from .view.login import registrazione_view
from .view.home import home
from .view.area_privata import area_privata
from .view.area_operatore import area_operatore
from .view.invia_ticket import invia_ticket
from.view.conferma_ticket import conferma_ticket


urlpatterns = [
    # path('admin/', admin.site.urls),
    path("", home, name="home" ),
    path("il_1522/", il_1522, name="il_1522"),
    path("login/", registrazione_view, name="login"),
    path("area_privata/", area_privata, name="area_privata"),
    path("area_operatore/", area_operatore, name="area_operatore"),
    path("invia_ticket", invia_ticket, name="invia_ticket"),
    path("conferma_ticket/<int:ticket>/", conferma_ticket, name="conferma_ticket")
]


#urlpatterns = [
#     path("", home, name="home" )
# ]