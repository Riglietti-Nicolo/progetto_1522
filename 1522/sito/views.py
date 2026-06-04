from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, 'home.html')

def il_1522(request):
    return render(request, "il_1522.html")




# # @login_required
# def area_privata(request):
#     return render(request, "area_privata.hmtl")