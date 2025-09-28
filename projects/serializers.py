from rest_framework import serializers
from .models import Project

class ProjectSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source='owner.email')

    class Meta:
        model = Project
        fields = ['id', 'title', 'description', 'deadline', 'owner', 'members', 'created_at']
