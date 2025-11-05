from django.urls import path
from . import views

urlpatterns = [
    path('api/maneuvers/', views.maneuver_api, name='maneuver_api'),
]
