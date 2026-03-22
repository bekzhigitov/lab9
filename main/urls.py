from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('about', views.about),
    path('projects/<int:id>', views.project),
    path('info', views.info),
]