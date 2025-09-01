from django.shortcuts import render
from django.http import HttpRequest
from .models import *


# Create your views here.
def home(requests: HttpRequest):
    portfolio = Portfolio.objects.all()
    category = Category.objects.all()
    context = {
        'title': 'My portfolio',
        'portfolio': portfolio,
        'category': category,
    }
    return render(requests, 'pages/home.html', context=context)

