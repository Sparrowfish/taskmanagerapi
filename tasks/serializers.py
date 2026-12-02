
from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Task

User = get_user_model()


class TaskSerializer(serializers.ModelSerializer):
    assigned_users = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=User.objects.all(),
        required=False
    )

    project = serializers.ReadOnlyField(source='project.title')

    class Meta:
        model = Task
        fields = [
            'id',
            'title',
            'description',
            'due_date',
            'status',
            'assigned_users',
            'project',
            'created_at'
        ]
        read_only_fields = ['id', 'project', 'created_at']

    def validate_assigned_users(self, assigned_users):
        project = (
            self.instance.project
            if self.instance
            else self.context.get('project')
        )

        if project is None:
            raise serializers.ValidationError(
                "A project must be provided."
            )

        allowed_user_ids = set(
            project.members.values_list('id', flat=True)
        )
        allowed_user_ids.add(project.owner_id)

        for user in assigned_users:
            if user.id not in allowed_user_ids:
                raise serializers.ValidationError(
                    f"{user.email} is not a member of this project."
                )

        return assigned_users
