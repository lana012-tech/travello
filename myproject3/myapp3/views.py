
# Create your views here.

from django.shortcuts import render
from django.http import HttpResponse
from .models import Place,Team

# Create your views here.

def home (request):
    return  HttpResponse('helloworld')

def index(request):
    obj=Place.objects.all()
    obj1=Team.objects.all()
    return render(request,"index.html",{'result':obj,'result1':obj1})