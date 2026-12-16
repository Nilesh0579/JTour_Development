import random
from django.shortcuts import render, redirect
from .models import ContactMessage, Destination, Booking
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from datetime import date
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

# Create your views here.

# Create the home view

def home(request):
    destinations = list(Destination.objects.all())
    random_destinations = random.sample(destinations, min(len(destinations), 3))

    return render(request, 'core/home.html', {'destinations': random_destinations})

# Create the about view

def about(request):
    return render(request,'core/about.html')

# Create the Destination view
def explore(request):
    query = request.GET.get('q', '')
    destinations = Destination.objects.all()

    if query:
        destinations = destinations.filter(name__icontains=query) | destinations.filter(location__icontains=query)
    return render(request,'core/explore.html',{'destinations': destinations, 'query':query})

# Create the contact page view
# Create the Contact page view

def contact_page(request):
    return render(request, 'core/contact.html')

#Create the destination detail view

def destination_detail(request, destination_id):
    destination = Destination.objects.get(id=destination_id)
    return render(
        request,
        'core/destination_detail.html',
        {'destination': destination}
    )

# Create the booking view
@login_required
def create_booking(request, destination_id):

    if request.method != 'POST':
        return HttpResponse("Invalid request.")

    booking_date = request.POST.get('booking_date')

    if not booking_date:
        return HttpResponse("Booking date is required.")

    if booking_date < str(date.today()):
        return HttpResponse("Booking date cannot be in the past.")

    visitors = request.POST.get('visitors')

    if not visitors:
        return HttpResponse("Number of visitors is required.")

    if not visitors.isdigit() or int(visitors) <= 0:
        return HttpResponse("Number of visitors must be a positive number.")

    destination = Destination.objects.filter(id=destination_id).first()

    if destination is None:
        return HttpResponse("Selected destination not found.")

    booking = Booking.objects.create(
        user=request.user,
        destination=destination,
        booking_date=booking_date,
        visitors=int(visitors)
    )

    return HttpResponse(f"""
        <h2>Booking Confirmed!</h2>
        <p>Booking Reference: JT-{booking.id}</p>
        <p>Destination: {booking.destination.name}</p>
        <p>Booking Date: {booking.booking_date}</p>
        <p>Visitors: {booking.visitors}</p>
        <p>Status: {booking.status}</p>
    """)

# Create My Bookings view
@login_required
def my_bookings(request):

    bookings = Booking.objects.filter(user=request.user)

    return render(
        request,
        'core/my_bookings.html',
        {'bookings': bookings}
    )

# Create Dashboard view
@login_required
def dashboard(request):

    bookings = Booking.objects.filter(user=request.user)

    total_bookings = bookings.count()
    pending_bookings = bookings.filter(status='Pending').count()
    confirmed_bookings = bookings.filter(status='Confirmed').count()
    cancelled_bookings = bookings.filter(status='Cancelled').count()

    return render(
        request,
        'core/dashboard.html',
        {
            'bookings': bookings,
            'total_bookings': total_bookings,
            'pending_bookings': pending_bookings,
            'confirmed_bookings': confirmed_bookings,
            'cancelled_bookings': cancelled_bookings
        }
    )

# Create the contact view

def contact(request):
    if request.method == 'POST':
        name =request.POST.get('name')
        email =request.POST.get('email')
        subject =request.POST.get('subject')
        message =request.POST.get('message')

        if not name or not email or not subject or not message:
            return HttpResponse("All fields are required.")
        
        ContactMessage.objects.create(name=name, email=email, subject=subject, message=message)
        return HttpResponse("Thank you for contacting us. We will get back to you soon.")
    return HttpResponse("Invalid request method. Please use POST to submit the contact form.")

# Create the signup view

def signup(request):
    if request.method == 'POST':
        name = request.POST.get('name','').strip()
        email = request.POST.get('email','').strip()
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not name or not email or not password or not confirm_password:
            return HttpResponse("All field are required.")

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

    return redirect('/')

# Create the logout view
@require_POST
def logout(request):
    auth_logout(request)
    return redirect('/')
