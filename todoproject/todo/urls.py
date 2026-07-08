from django.urls import path
from . import views

app_name = "todo"

urlpatterns = [
    path("", views.task_list, name="task_list"),

    path("signup/", views.signup, name="signup"),
    path("login/", views.login, name="login"),
    path("logout/", views.logout, name="logout"),

    path("create/", views.task_created, name="task_create"),
    path("update/<int:pk>/", views.task_update, name="task_update"),
    path("delete/<int:pk>/", views.task_delete, name="task_delete"),
    path("toggle/<int:pk>/", views.task_toggle_complete, name="task_toggle_complete"),
]