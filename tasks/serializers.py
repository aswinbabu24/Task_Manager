from rest_framework import serializers
from tasks.models import project,Task

class projectSerializer(serializers.ModelSerializer):

    class Meta:

        model = project
        fields = "__all__"

class TaskSerializer(serializers.ModelSerializer):

    class Meta:

        model = Task
        fields = "__all__"
