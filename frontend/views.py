from django.shortcuts import render, redirect
import subprocess

# Create your views here.
def index(request):
    return render(request, "index.html")

def start_view(request):
    subprocess.Popen(['python', 'frontend/tkinter/main.py'])
    return render(request, "success.html")