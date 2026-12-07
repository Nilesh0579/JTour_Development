from django.shortcuts import render
from .models import ContactMessage, Destination
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.shortcuts import redirect

# Create your views here.

# Create the home view

def home(request):
    destinations = Destination.objects.all()

    return render(
        request,
        'core/index.html',
        {'destinations': destinations}
    )

#Create the destination detail view

def destination_detail(request, destination_id):
    destination = Destination.objects.get(id=destination_id)

    return render(
        request,
        'core/destination_detail.html',
        {'destination': destination}
    )

# Create the contact view

def contact(request):
    if request.method == 'POST':
        name =request.POST.get('name')
        email =request.POST.get('email')
        subject =request.POST.get('subject')
        message =request.POST.get('message')
        ContactMessage.objects.create(name=name, email=email, subject=subject, message=message)
        return HttpResponse("Thank you for contacting us. We will get back to you soon.")
    return HttpResponse("Invalid request method. Please use POST to submit the contact form.")

# Create the signup view

def signup(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            return HttpResponse("Passwords do not match.")

        if User.objects.filter(username=email).exists():
            return HttpResponse("This email is already registered.")

        User.objects.create_user(
            username=email,
            email=email,
            first_name=name,
            password=password
        )

        return HttpResponse("Registration successful!")

    return HttpResponse("Invalid request.")

# Create the login view

def user_login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user= authenticate(
            request,
            username=email, 
            password=password
        )

        if user is not None:
            auth_login(request, user)
            return HttpResponse("Login successful!")
        else:
            return HttpResponse("Invalid email or password.")

    return HttpResponse("Invalid request.")

# Create the logout view

def logout(request):
    auth_logout(request)
    return redirect('/')
