from rest_framework import viewsets
from .models import Task
from .serializers import TaskSerializer

# Simple CRUD viewset
class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.order_by("-created_at")
    serializer_class = TaskSerializer
