from django.shortcuts import render, redirect
from users.forms import RegisterForm, LoginForm
from django.contrib.auth.hashers import make_password # used for make password
from django.http import HttpResponse
# send mail
from django.conf import settings
from django.core.mail import send_mail

from django.contrib.auth import authenticate, login, logout

def RegisterView(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form=form.save(commit=False)
            pwd=form.password
            form.password= make_password(pwd)
            email_from = settings.EMAIL_HOST_USER
            recipient_list = [form.email,]
            subject = "Welcome to my website"
            message = f"Hi, {form.username}, thank you for registering in my website"
            send_mail(subject,message,email_from,recipient_list)
            form.save()
            return HttpResponse('Registered successfully')
        else:
            context = {'form':form}
            return render(request,'register.html',context=context)
    form = RegisterForm()
    context = {'form':form}
    return render(request,'register.html',context=context)

def LoginView(request):
    if request.method == 'POST':
        username= request.POST['username']
        password= request.POST['password']
            # authenticate - automatically check with database
        user = authenticate(username=username,password=password)

        if user is not None:
            login(request, user)
            return redirect('index')
    form=LoginForm()
    return render(request,'login.html',context={'form':form})

def LogoutView(request):
    logout(request)
    return redirect('index')