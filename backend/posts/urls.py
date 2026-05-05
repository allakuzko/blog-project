from django.urls import path
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from .views import PostViewSet, RegisterView  # 👈 додай RegisterView

router = DefaultRouter()
router.register(r'posts', PostViewSet)

urlpatterns = router.urls + [
    path('token/', obtain_auth_token),
    path('register/', RegisterView.as_view()),  # 👈 додай
]