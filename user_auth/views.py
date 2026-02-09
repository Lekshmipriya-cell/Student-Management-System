from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import ResetPassword
from  base.models import Student 



def login_(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        u = authenticate(username = username, password = password)
        if u:
            login(request,u)
            return redirect('home')
        else:
            # return render(request,'login_.html',{'status':True})
            messages.error(request,'Invalid username or password!!')
            return render(request,'login_.html')
    return render(request,'login_.html')

def register(request):
    if request.method == 'POST':
        fname = request.POST['fname']
        lname = request.POST['lname']
        email = request.POST['email']
        username = request.POST['username']
        password = request.POST['password']
        u = User.objects.create(
            first_name = fname,
            last_name = lname,
            email = email,
            username = username,
        )
        u.set_password(password)
        u.save()
        return redirect('login_')
    return render(request,'register.html')

def logout_(request):
    logout(request)
    return redirect('login_')


@login_required(login_url='login_')
def profile(request):
    user_data=User.objects.get(username=request.user.username)
    student=Student.objects.get(user=request.user)
    return render(request,'profile.html',{'data':user_data,'student':student})
# def profile(request):
#     b = Update.objects.filter(user = request.user, is_delete=False).last()
#     if b:
#         a = b
#     else:
#         a = Student.objects.get(user = request.user)
#     return render(request,'profile.html',{'data':a})

def forget_psswd(request):
    if request.method=='POST':
        username=request.POST.get('username')

        if User.objects.filter(username=username).exists():
            request.session['fp_user']=username
            return redirect('new_password')
            
        else:   
            messages.error(request,'User not found!!')
            return render(request,'forget_psswd.html')
    return render(request,'forget_psswd.html')
    
def new_password(request):
    username=request.session.get('fp_user')

    if username==None:
        return redirect('forget_psswd')
    
    u=User.objects.get(username=username)
    if request.method=='POST':
        new=request.POST.get('new_pass')
        
        u.set_password(new)
        u.save()
        del request.session['fp_user']
        messages.success(request,'New Password updated successfully!!')
        return redirect('login_')
    return render(request,'new_password.html')

@login_required(login_url='login_')
def reset(request):
    form=ResetPassword()

    if not User.objects.filter(username=request.user.username).exists():
        return render(request,'reset.html',{'form':form,'user_not_found':True})

    if request.method=='POST':
        old_psswd=request.POST.get('old_psswd')
        new_psswd=request.POST.get('new_psswd')

        u=authenticate(username=request.user.username,password=old_psswd)

        if u:
            request.user.set_password(new_psswd)
            request.user.save()

            messages.success(request,'Password updated successfully')
            return redirect('profile')

        else:
            messages.error(request,'Old password is wrong')
    return render(request,'reset.html',{'form':form})