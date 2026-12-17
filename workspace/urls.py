from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
urlpatterns = [
 path("", views.home, name="home"),
 path("register/", views.register, name="register"),
 path("login/", auth_views.LoginView.as_view(template_name="workspace/login.html"), name="login"),
 path("logout/", auth_views.LogoutView.as_view(), name="logout"),
 path("dashboard/", views.dashboard, name="dashboard"),
 path("projects/create/", views.project_create, name="project_create"),
 path("projects/<int:pk>/", views.project_detail, name="project_detail"),
 path("projects/<int:pk>/members/", views.add_member, name="add_member"),
 path("projects/<int:pk>/tasks/create/", views.task_create, name="task_create"),
 path("tasks/<int:pk>/", views.task_detail, name="task_detail"),
 path("tasks/<int:pk>/status/", views.task_status, name="task_status"),
 path("notifications/read/", views.read_notifications, name="read_notifications"),
]
