from rest_framework import serializers
from .models import *

class FiliereSerializer(serializers.ModelSerializer):
    class Meta:
        model = Filiere
        fields = '__all__'

class MatiereSerializer(serializers.ModelSerializer):
    filiere= serializers.StringRelatedField()
    
    class Meta:
        model= Matiere
        fields= '__all__'