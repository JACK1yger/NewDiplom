from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import (
    IsAuthenticated,
    AllowAny,
    SAFE_METHODS
)

from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Content
from .serializers import ContentSerializer
from .permissions import HasPermission


class MeView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        user = request.user

        return Response({
            "username": user.username,
            "role": user.userprofile.role.name
        })


class ContentViewSet(ModelViewSet):

    queryset = Content.objects.all().order_by('-created_at')
    serializer_class = ContentSerializer

    # 🔥 GET доступен всем
    # 🔥 POST/PATCH/DELETE только авторизованным
    def get_permissions(self):

        # ЧТЕНИЕ → ВСЕМ
        if self.request.method in SAFE_METHODS:
            return [AllowAny()]

        # ИЗМЕНЕНИЕ → ТОЛЬКО АВТОРИЗОВАННЫМ
        return [IsAuthenticated(), HasPermission()]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    def perform_update(self, serializer):
        serializer.save(author=self.request.user)