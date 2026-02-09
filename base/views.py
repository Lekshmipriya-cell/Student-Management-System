from django.shortcuts import render, redirect,get_object_or_404
from .models import course, Student, CourseStudent 
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.contrib.auth.models import User


@login_required(login_url='login_')
def home(request):
    return render(request,'home.html')

@login_required(login_url='login_')
def course_(request):
    # a = course.objects.all()
    if 'q' in request.GET:
        q = request.GET.get('q')
        a = course.objects.filter(
            Q(course_name__icontains = q) | Q(course_code__icontains = q)
        )
        print(a)
    else:
        a = course.objects.all()
    return render(request,'course.html',{'data': a})

@login_required(login_url='login_')
def student_form(request):
    user = request.user
    if Student.objects.filter(user = user).exists():
        messages.error(request,"student profile already exist, click 'edit profile' to change your profile")
        return redirect('profile')
    else:
        if request.method == 'POST':
          
            fname = request.POST['fname']
            lname = request.POST['lname']
            email = request.POST['email']
            contact = request.POST['contact']
            address = request.POST['address']
            branch = request.POST['branch']
            Student.objects.create(
               user = user,
           
               first_name = fname,
               last_name = lname,
               email = email,
               contact = contact,
               address = address,
               branch = branch
               )
            messages.success(request,'Student profile created successfully..!!')
            return redirect('home')
        return render(request,'student_form.html')

@login_required(login_url='login_')
def enroll(request,pk):
    # student = Student.objects.get(user = request.user)
    # course_dt = course.objects.get(id=pk)
    # print(student,course_dt)
    student_dt = get_object_or_404(Student,user = request.user)
    course_dt = get_object_or_404(course, id = pk)
    if CourseStudent.objects.filter(student = student_dt, course = course_dt).exists():
        messages.warning(request,'you have already enrolled for this course')
        return redirect('course')
    CourseStudent.objects.create(
        student = student_dt,
        course = course_dt
    )
    messages.success(request, 'Enrolled successfully!')
    return redirect('course')

@login_required(login_url='login_')
def enroll_list(request):
    student = Student.objects.get(user=request.user)
    # a = CourseStudent.objects.select_related('student','course')
    a = CourseStudent.objects.filter(student=student,is_delete = False).select_related('student', 'course')
    return render(request,'enroll_list.html',{'data':a})

@login_required(login_url='login_')
def update_list(request):
    student=Student.objects.get(user=request.user)
    user=User.objects.get(username=request.user.username)
    if request.method=='POST':
        new_fname=request.POST.get('f_name')
        new_lname=request.POST.get('l_name')
        new_email=request.POST.get('email')
        new_contact=request.POST.get('c_number')
        new_address=request.POST.get('add')
        new_branch=request.POST.get('branch_name')
        new_user=request.POST.get('u_name')

        user.first_name=new_fname
        user.last_name=new_lname
        user.email=new_email
        user.username=new_user
        student.fname=new_fname
        student.lname=new_lname
        student.email=new_email
        student.contact=new_contact
        student.address=new_address
        student.branch=new_branch
        
        student.save()
        user.save()
        messages.success(request,'Profile updated successfully!!')
        return redirect('profile')
    return render(request,'update_list.html')

# @login_required(login_url='login_')
# def update_list(request):
#     if request.method == 'POST':
    
#         new_fname = request.POST['newfname']
#         new_lname = request.POST['newlname']
#         new_email = request.POST['newemail']
#         new_contact = request.POST['newcontact']
#         new_address = request.POST['newaddress']
#         new_branch = request.POST['newbranch']
#         Update.objects.create(
#             user = request.user, 
#             first_name = new_fname,
#             last_name = new_lname,
#             email = new_email,
#             contact = new_contact,
#             address = new_address,
#             branch = new_branch
#         )
#         messages.success(request, "Your profile updated successfully!")
#         return redirect('update_list') 
#     return render(request,'update_list.html')

def delete_course(request,pk):
    student=Student.objects.get(user=request.user)
    delete=CourseStudent.objects.get(student=student,id=pk)
    delete.is_delete=True
    delete.save()
    return redirect('trash')

@login_required(login_url='login_')
def trash(request):
    student=Student.objects.get(user=request.user)
    delete=CourseStudent.objects.filter(student=student,is_delete=True)
    return render(request,'trash.html',{'data':delete})

def delete_permanent(request,pk):
    item=CourseStudent.objects.get(id=pk)
    item.delete()
    messages.warning(request,'Course deleted permanently....!!')
    return redirect('trash')
