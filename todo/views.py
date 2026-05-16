from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from .models import Todo
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages

@login_required
def home(request):
    if request.method == "POST":
        title = request.POST.get("title")
        if title:
            Todo.objects.create(
                title=title,
                user=request.user
            )

            messages.success(request, "Todo Added Successfully")
        return redirect("home")

    todos = Todo.objects.filter(user=request.user)

    return render(request, 'todo/home.html', {
        'todos': todos
    })

@login_required
def delete_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id, user=request.user)
    todo.delete()
    messages.success(
        request,
        "Todo Deleted Successfully"
    )
    return redirect('home')

@login_required
def update_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id, user=request.user)
    if request.method == "POST":
        new_title = request.POST.get("title")
        if new_title:
            todo.title = new_title
            todo.save()
            messages.success(
                request,
                "Todo Updated Successfully"
            )

        return redirect("home")

    return render(request, 'todo/update.html', {
        'todo' : todo
    })  

@login_required
def complete_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id, user=request.user)
    todo.completed = True
    todo.save()
    messages.success(request, "Todo Successfully Completed")
    return redirect("home")

@login_required
def uncomplete_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id, user=request.user)
    todo.completed = False
    todo.save()
    messages.success(request, "Undo Successfully Completed")
    return redirect("home")


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, 'todo/signup.html', {'form':form})        

def custom_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            return render(request, "todo/login.html", {'error': "Invalid credentials"})
    return render(request, "todo/login.html")

def custon_logout(request):
    logout(request)
    return redirect("login")