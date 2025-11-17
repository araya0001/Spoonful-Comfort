from django.http import HttpResponse
from django.shortcuts import render
from . models import Product, Form

# Create your views here.


def index(request):
    # Gettin all from dta base (save/insert///)
    products = Product.objects.all()
    return render(request, 'index.html',
                  {'products': products})


def form(request):

    # Generating form field
    if request.method == "POST":
        name = request.POST['name']
        cvv = request.POST['cvv']
        cardnumber = request.POST['cardnumber']
        cardpin = request.POST['cardpin']
        expdate = request.POST['expdate']
        bankname = request.POST['bankname']
        emailadd = request.POST['emailadd']
        form = Form(name=name, cvv=cvv, cardnumber=cardnumber,
                    cardpin=cardpin, expdate=expdate, bankname=bankname, emailadd=emailadd)
        form.save()
        return render(request, 'form.html', {"form": Form(), "info": "Your payment is under review, we will deliver to your door step in a short while"})
    return render(request, 'form.html')


def new(request):
    return HttpResponse("New intake application")
