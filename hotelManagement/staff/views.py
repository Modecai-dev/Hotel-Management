from django.shortcuts import render, redirect
from .models import Staff
from .forms import StaffForm, StaffLoginForm
from django.contrib.auth import login as log, logout
from django.contrib.auth.hashers import make_password, check_password

# Create your views here.
def login(request):
    if request.method == 'POST':
        form = StaffLoginForm(request, data = request.POST)

        if form.is_valid():
            user = form.get_user()
            log(request, user)
            return redirect('rooms_list')
    else:
        form = StaffLoginForm()

    return render(request, 'staff/login.html', {'form': form})


def register(request):
    if request.method == 'POST':
        form =  StaffForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = StaffForm()
            
    return render(request, 'staff/register.html', {'form': form})


# def regCopy(request):

#     if request.method == 'POST':
#         username = request.POST['username']
#         email = request.POST['email']
#         password = request.POST['password']
#         hashedPwd = make_password(password)

#         if Usar.objects.filter(user_name = username).first():
#             print('User name exists!')

#             return redirect('login')
#         else:
#             print('User name doesnt exist!')

#             register = Usar.objects.create(
#                 user_name = username,
#                 email = email,
#                 password = hashedPwd
#             )
#             return redirect('login')
#     else:
#         return render(request, 'staff/register.html')