from django.shortcuts import render,redirect,get_object_or_404
from django.urls import reverse
from .models import Task
from django.contrib.auth.models import User
from django.contrib.auth.hashers import check_password,make_password


def task_list(request):

    if "user_id" not in request.session:
        return redirect("todo:login")
    tasks = Task.objects.filter(
        user_id=request.session["user_id"]
    ).order_by("-created_at")

    return render(request, "todo/task_list.html", {
        "tasks": tasks
    })

def task_created(request):

    if "user_id" not in request.session:
        return redirect("todo:login")

    if request.method == "POST":

        title = request.POST.get("title", "").strip()
        description = request.POST.get("description", "").strip()

        if title:

            user = User.objects.get(id=request.session["user_id"])

            Task.objects.create(
                user=user,
                title=title,
                description=description
            )

            return redirect(reverse("todo:task_list"))

        return render(request, "todo/task_form.html", {
            "error": "Title is required."
        })

    return render(request, "todo/task_form.html")



def task_update(request, pk):

    if "user_id" not in request.session:
        return redirect("todo:login")

    task = get_object_or_404(
        Task,
        pk=pk,
        user_id=request.session["user_id"]
    )

    if request.method == "POST":

        title = request.POST.get("title", "").strip()
        description = request.POST.get("description", "").strip()
        completed = request.POST.get("completed") == "on"
        if title:

            task.title = title
            task.description = description
            task.completed = completed

            task.save()

            return redirect(reverse("todo:task_list"))

        return render(request, "todo/task_form.html", {
            "task": task,
            "error": "Title is required."
        })

    return render(request, "todo/task_form.html", {
        "task": task
    })

def task_delete(request, pk):

    if "user_id" not in request.session:
        return redirect("todo:login")

    task = get_object_or_404(
        Task,
        pk=pk,
        user_id=request.session["user_id"]
    )

    if request.method == "POST":
        task.delete()
        return redirect(reverse("todo:task_list"))

    return render(request, "todo/task_confirm_delete.html", {
        "task": task
    })


def task_toggle_complete(request, pk):

    if "user_id" not in request.session:
        return redirect("todo:login")

    task = get_object_or_404(
        Task,
        pk=pk,
        user_id=request.session["user_id"]
    )

    task.completed = not task.completed
    task.save()

    return redirect(reverse("todo:task_list"))

def signup(request):

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm = request.POST.get("confirm")

        if password != confirm:
            return render(request, "todo/signup.html",
                          {"error":"Passwords do not match"})

        if User.objects.filter(username=username).exists():
            return render(request, "todo/signup.html",
                          {"error":"Username already exists"})

        User.objects.create(
            username=username,
            email=email,
            password=make_password(password)
        )

        return redirect("todo:login")

    return render(request,"todo/signup.html")

def login(request):

    if request.method=="POST":

        username=request.POST.get("username")
        password=request.POST.get("password")

        try:

            user=User.objects.get(username=username)

            if check_password(password,user.password):

                request.session["user_id"]=user.id
                request.session["username"]=user.username

                return redirect("todo:task_list")

            else:

                return render(request,
                              "todo/login.html",
                              {"error":"Invalid Password"})

        except User.DoesNotExist:

            return render(request,
                          "todo/login.html",
                          {"error":"User does not exist"})

    return render(request,"todo/login.html")

def logout(request):

    request.session.flush()

    return redirect("todo:login")  
        
        
