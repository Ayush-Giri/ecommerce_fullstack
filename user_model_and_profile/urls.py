from rest_framework.routers import DefaultRouter
from user_model_and_profile import views
from django.urls import path, include


router = DefaultRouter()
router.register(r'', views.CreateUser)


urlpatterns = [
    path('me/', views.MeView.as_view()),
    path('change-password/', views.ChangePasswordView.as_view()),
    path('', include(router.urls))
]