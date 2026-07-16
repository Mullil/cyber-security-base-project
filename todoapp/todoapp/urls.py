from . import views
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path("<int:user_id>/", views.todo_list, name="todo_list"),
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("logout/", views.login_view, name="logout"),
]