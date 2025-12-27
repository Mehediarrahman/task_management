from django.shortcuts import render,redirect,HttpResponse
from myApp.models import *
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required


def homePage(request):     
    return render(request,"home_page.html")

def signupPage(request):
    if request.method == "POST":
        username = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        profile_picture = request.FILES.get('profile_picture')
        bio = request.POST.get('bio')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password==confirm_password:
            CustomUserModel.objects.create_user(
                username = username,
                first_name = first_name,
                last_name = last_name,
                email = email,
                profile_picture = profile_picture,
                bio = bio,
                password = password,

            )
            return redirect("loginPage")
        
    return render(request,"signup_page.html")


def loginPage(request):
    if request.method == "POST":
        username = request.POST.get('username')     
        password = request.POST.get('password') 

        

        user = authenticate(username=username,password=password)
        if user:
            login(request,user)
            return redirect("dashboardPage")

      
        
    return render(request,"login_page.html")

def logoutPage(request):     
    logout(request)
    return redirect("loginPage")

@login_required
def taskPage(request):
    if request.method == "POST":
        title = request.POST.get('title')     
        description = request.POST.get('description') 
        due_date = request.POST.get('due_date')     
        priority = request.POST.get('priority') 
        status = request.POST.get('status')   
        print("Title :  ", title)


        savedata=TaskModel(
            title = title,
            description = description,
            due_date = due_date,
            priority = priority,
            status = status,

        )      
        savedata.save()   
        return redirect("taskPage")   
    
    get_task = TaskModel.objects.all()
    context = {
        'get_task':get_task,
    }         

    return render(request,"task_page.html",context)
@login_required
def taskEditPage(request,id):
    get_task_info = TaskModel.objects.get(id=id)
    if request.method == "POST":
        title = request.POST.get('title')     
        description = request.POST.get('description') 
        due_date = request.POST.get('due_date')     
        priority = request.POST.get('priority') 
        status = request.POST.get('status')   
        


        savedata=TaskModel(
            id=id,
            title = title,
            description = description,
            due_date = due_date,
            priority = priority,
            status = status,

        )      
        savedata.save()   
        return redirect("taskPage")   
    
    get_task = TaskModel.objects.all()
    context = {
        'get_task':get_task,
        'get_task_info' : get_task_info,
    }         

    return render(request,"task_Edit_page.html",context)

@login_required
def taskDeletePage(request,id):  
    TaskModel.objects.get(id=id).delete()
    return redirect("taskPage")
    






@login_required
def dashboardPage(request):  
    # get_user_id = CustomUserModel.objects.get(id)
    get_task_info = TaskModel.objects.all()
    get_user_info = CustomUserModel.objects.all()
    context = {
        'get_task_info' : get_task_info,
        'get_user_info' : get_user_info,
    }



    return render(request,"dashboard_page.html",context)

