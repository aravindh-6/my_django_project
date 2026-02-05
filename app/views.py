from django.shortcuts import render
from .models import Student

def home(request):
    return render(request,'home.html')


def add(request):
    if request.method == 'POST':
        name = request.POST["name"]
        age = request.POST["age"]

        Student.objects.create(name=name,age=age)

        students = Student.objects.all()
    return render(request,'result.html',{'student':students})
