
from django.shortcuts import render
from .models import Note

def home_view(request): # Переконайтеся, що назва саме така
    notes_list = Note.objects.all()
    return render(request, 'notes/home.html', {'notes_list': notes_list})