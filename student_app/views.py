from django.shortcuts import render, redirect
from .models import Student
from .forms import StudentForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

@login_required(login_url='/login/')
def student_list(request):
    students = Student.objects.all()                           
    return render(request, 'list.html', {'students': students}) 

@login_required(login_url='/login/')
def add_student(request):
    if request.method == 'POST':                       
        Student.objects.create(                        
            name=request.POST['name'],
            age=request.POST['age'],
            email=request.POST['email'],
            phone=request.POST['phone']
        )
        return redirect('student_list')                 
    return render(request, 'add.html')      
   
# Create your views here.
@login_required(login_url='/login/')
def update_student(request,id):
    std=Student.objects.get(id=id)
    if request.method=='POST':
        std.name=request.POST['name']
        std.email=request.POST['email']
        std.age=request.POST['age']
        std.phone=request.POST['phone']
        std.save()
        return redirect('student_list')
    return render(request, 'update.html', {'std': std})

@login_required(login_url='/login/')
def add_student1(request):
    form = StudentForm()
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    return render(request, 'add1.html', {'form': form})

@login_required(login_url='/login/')
def delete_student(request,id):
    std=Student.objects.get(id=id)
    std.delete()
    return redirect('student_list')

@login_required(login_url='/login/')
def update_student1(request,id):
    std=Student.objects.get(id=id)
    form = StudentForm(instance=std)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=std)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    return render(request, 'update.html', {'form': form})
 



def student_register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        User.objects.create_user(username=username, password=password)
        return redirect('login_view')
    return render(request, 'register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('student_list')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    return render(request, 'login.html')

def student_logout(request):
    logout(request)
    return redirect("/login/")