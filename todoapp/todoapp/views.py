from django.db import connection
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.shortcuts import redirect, render
from .models import Todo


max_todos = 10

def todo_list(request, user_id):
    todos = Todo.objects.filter(user_id=user_id)
    error_message = None
    if len(todos) >= max_todos:
        error_message = "You already have 10 todos"
    if request.method == "POST" and len(todos) < max_todos:
        todo_titles = request.POST.getlist("title")
        Todo.objects.bulk_create([
            Todo(user_id=user_id, title=title) for title in todo_titles
        ])
        return redirect("todo_list", user_id=user_id)

    user_id = request.GET.get("id", user_id)
    with connection.cursor() as cursor:
        cursor.execute(
            f"SELECT * FROM todoapp_todo WHERE user_id = '{user_id}'"
        )
        rows = cursor.fetchall()
        todos = [{"id": row[0], "user_id": row[2], "title": row[1]} for row in rows]
        return render(request, "todos/list.html", {"todos": todos, "error": error_message})


"""
@login_required
def todo_list(request, user_id):
    if request.user.id != user_id:
        return render(request, "registration/login.html", {"register_form": True})
    todos = Todo.objects.filter(user=request.user)
    error_message = None
    if len(todos) >= max_todos:
        error_message = "You already have 10 todos"
    if request.method == "POST" and len(todos) < max_todos:
        title = request.POST.get("title")
        Todo.objects.create(user=request.user, title=title)
        return redirect("todo_list")
    todos = Todo.objects.filter(user=request.user)
    return render(request, "todos/list.html", {"todos": todos, "error": error_message})
"""

def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        if username and password:
            user = User.objects.create_user(username=username, password=password)
            login(request, user)
            return redirect("todo_list", user_id=user.id)
    return render(request, "registration/login.html", {"register_form": True})

"""
def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        if len(password) < 8:
            return render(request, "registration/login.html", {"register_form": True, "error": "Password must be at least 8 characters long!"})
        if username and password:
            user = User.objects.create_user(username=username, password=password)
            login(request, user)
            return redirect("todo_list")
    return render(request, "registration/login.html", {"register_form": True})
"""

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("todo_list", user_id=user.id)
    return render(request, "registration/login.html", {"login_form": True})