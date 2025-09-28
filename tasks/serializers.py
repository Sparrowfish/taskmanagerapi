from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    assigned_users = serializers.StringRelatedField(many=True)
    project = serializers.ReadOnlyField(source='project.title')

    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'due_date', 'status', 'assigned_users', 'project', 'created_at']
