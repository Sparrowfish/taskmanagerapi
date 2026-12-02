from django.db import models
from django.conf import settings
from projects.models import Project

class Task(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    due_date = models.DateField(blank=True, null=True)
    status = models.CharField(
        max_length=20, choices=[('To Do', 'To Do'), ('In Progress', 'In Progress'), ('Completed', 'Completed')], default='To Do')
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='tasks')
    assigned_users = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='tasks')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def is_assigned_to(self, user):
        return self.assigned_users.filter(
            pk=user.pk
        ).exists()    
