from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.http import JsonResponse, HttpResponseForbidden
from django.views.decorators.http import require_POST
from django.contrib.auth.models import User
from .models import Project, Task, Comment, Notification
from .forms import RegisterForm, ProjectForm, TaskForm, CommentForm

def home(request):
    return redirect("dashboard") if request.user.is_authenticated else redirect("login")

def register(request):
    if request.user.is_authenticated: return redirect("dashboard")
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("dashboard")
    return render(request, "workspace/register.html", {"form":form})

@login_required
def dashboard(request):
    projects = Project.objects.filter(members=request.user).distinct().order_by("-created_at")
    tasks = Task.objects.filter(project__in=projects)
    context = {
        "projects": projects,
        "total_tasks": tasks.count(),
        "active_tasks": tasks.exclude(status="done").count(),
        "completed_tasks": tasks.filter(status="done").count(),
        "my_tasks": tasks.filter(assignee=request.user).exclude(status="done")[:6],
        "notifications": request.user.notifications.filter(is_read=False)[:5],
    }
    return render(request, "workspace/dashboard.html", context)

@login_required
def project_create(request):
    form = ProjectForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        project = form.save(commit=False)
        project.owner = request.user
        project.save()
        project.members.add(request.user)
        messages.success(request, "Your workspace is ready.")
        return redirect("project_detail", pk=project.pk)
    return render(request, "workspace/project_form.html", {"form":form})

def is_member(project, user):
    return project.members.filter(pk=user.pk).exists()

@login_required
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if not is_member(project, request.user): return HttpResponseForbidden("You are not a project member.")
    tasks = project.tasks.select_related("assignee", "created_by")
    return render(request, "workspace/project_detail.html", {"project":project,
        "todo":tasks.filter(status="todo"), "progress":tasks.filter(status="progress"),
        "done":tasks.filter(status="done")})

@login_required
def add_member(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if project.owner != request.user: return HttpResponseForbidden("Only the project owner can add members.")
    if request.method == "POST":
        username = request.POST.get("username","").strip()
        user = User.objects.filter(username=username).first()
        if user:
            project.members.add(user)
            Notification.objects.create(recipient=user, message=f"You were added to project: {project.name}", url=f"/projects/{project.pk}/")
            messages.success(request, f"{username} added to the team.")
        else: messages.error(request, "No user found with that username.")
    return redirect("project_detail", pk=pk)

@login_required
def task_create(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if not is_member(project, request.user): return HttpResponseForbidden()
    form = TaskForm(request.POST or None, project=project)
    if request.method == "POST" and form.is_valid():
        task = form.save(commit=False)
        task.project, task.created_by = project, request.user
        task.save()
        if task.assignee and task.assignee != request.user:
            Notification.objects.create(recipient=task.assignee, message=f"You were assigned: {task.title}", url=f"/tasks/{task.pk}/")
        return redirect("project_detail", pk=pk)
    return render(request, "workspace/task_form.html", {"form":form, "project":project})

@login_required
def task_detail(request, pk):
    task = get_object_or_404(Task.objects.select_related("project"), pk=pk)
    if not is_member(task.project, request.user): return HttpResponseForbidden()
    form = CommentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        comment = form.save(commit=False)
        comment.task, comment.author = task, request.user
        comment.save()
        for member in task.project.members.exclude(pk=request.user.pk):
            Notification.objects.create(recipient=member, message=f"New comment on {task.title}", url=f"/tasks/{task.pk}/")
        return redirect("task_detail", pk=pk)
    return render(request, "workspace/task_detail.html", {"task":task, "form":form})

@login_required
@require_POST
def task_status(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if not is_member(task.project, request.user): return JsonResponse({"error":"forbidden"}, status=403)
    status = request.POST.get("status")
    if status not in dict(Task.STATUS): return JsonResponse({"error":"invalid status"}, status=400)
    task.status = status
    task.save(update_fields=["status"])
    return redirect("project_detail", pk=task.project_id)

@login_required
@require_POST
def read_notifications(request):
    request.user.notifications.filter(is_read=False).update(is_read=True)
    return redirect("dashboard")
