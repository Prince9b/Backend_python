from django.shortcuts import render
from rest_framework import generics
from .models import *
from .serializers import *

# Create your views here.

class FiliereListCreateView(generics.ListCreateAPIView):
    queryset = Filiere.objects.all()
    serializer_class = FiliereSerializer


class FiliereDeleteUpdateRetrieveView(generics.RetrieveUpdateDestroyAPIView):
    queryset= Filiere.objects.all()
    serializer_class = FiliereSerializer
    
class MatiereListCreateView(generics.ListCreateAPIView):
    queryset= Matiere.objects.all()
    serializer_class= MatiereSerializer
    
class MatiereDeleteUpdateRetrieveView(generics.RetrieveUpdateDestroyAPIView):
    queryset= Matiere.objects.all()
    serializer_class = MatiereSerializer