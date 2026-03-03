from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('professor/<int:professor_id>/', views.details, name='details'),
]