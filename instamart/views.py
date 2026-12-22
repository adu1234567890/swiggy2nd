from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def electronic(request):
    return HttpResponse ("<h1> We Are Live Now You Can Purchase")