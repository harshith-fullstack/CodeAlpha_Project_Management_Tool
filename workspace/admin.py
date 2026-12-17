from django.contrib import admin
from .models import Project, Task, Comment, Notification
admin.site.register([Project, Task, Comment, Notification])
