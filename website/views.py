from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.http import HttpResponse
from django.template import loader


# Create your views here.
def home(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        # Authenticate
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            # messages.success(request, "You have been logged in!")
            return redirect("login")
        else:
            messages.success(request, "Username and Password incorrect !")
            return redirect("home")
    else:
        template = loader.get_template("website/home.html")
        context = {}
        return HttpResponse(template.render(context, request))

def login_user(request):
    template = loader.get_template("login/home.html")
    context = {}
    return HttpResponse(template.render(context, request))

def logout_user(request):
    logout(request)
    # messages.success(request, "You have been logged out!")
    return redirect("home")

def dashboard(request):
    template = loader.get_template("login/home.html")
    context = {}
    return HttpResponse(template.render(context, request))

def products(request):
    template = loader.get_template("login/products.html")
    context = {}
    return HttpResponse(template.render(context, request))

def customer(request):
    template = loader.get_template("login/customer.html")
    context = {}
    return HttpResponse(template.render(context, request))
