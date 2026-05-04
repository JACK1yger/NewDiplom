from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import ContentViewSet
from .views import MeView

router = DefaultRouter()
router.register(r'content', ContentViewSet)

urlpatterns = router.urls

urlpatterns += [
    path('me/', MeView.as_view()),
]