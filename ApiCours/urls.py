from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path('filiere/', FiliereListCreateView.as_view() ),
    path('filiere/<int:pk>/', FiliereDeleteUpdateRetrieveView.as_view()),
    path('matiere/', MatiereListCreateView.as_view()),
    path('matiere/<int:pk>/', MatiereDeleteUpdateRetrieveView.as_view()),
]
