from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Event

# ---- AUTH VIEWS ----

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email    = request.POST.get('email')
        password = request.POST.get('password')
        if User.objects.filter(username=username).exists():
            return render(request, 'events/register.html', {'error': 'Username already exists!'})
        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        return redirect('event_list')
    return render(request, 'events/register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('event_list')
        return render(request, 'events/login.html', {'error': 'Wrong username or password!'})
    return render(request, 'events/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

# ---- EVENT VIEWS ----

@login_required(login_url='login')
def event_list(request):
    events = Event.objects.all().order_by('date')
    return render(request, 'events/list.html', {'events': events})

@login_required(login_url='login')
def add_event(request):
    if request.method == 'POST':
        Event.objects.create(
            title=request.POST.get('title'),
            description=request.POST.get('description'),
            date=request.POST.get('date'),
            location=request.POST.get('location'),
            capacity=request.POST.get('capacity'),
            organizer=request.user
        )
        return redirect('event_list')
    return render(request, 'events/add_event.html')

@login_required(login_url='login')
def delete_event(request, id):
    event = get_object_or_404(Event, id=id)
    if request.method == 'POST':
        event.delete()
        return redirect('event_list')
    return render(request, 'events/delete_event.html', {'event': event})

@login_required(login_url='login')
def update_event(request, id):
    event = get_object_or_404(Event, id=id)
    if request.method == 'POST':
        event.title       = request.POST.get('title')
        event.description = request.POST.get('description')
        event.location    = request.POST.get('location')
        event.capacity    = request.POST.get('capacity')
        event.save()
        return redirect('event_list')
    return render(request, 'events/update_event.html', {'event': event})