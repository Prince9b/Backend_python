from django.db import models

# Create your models here.

class Filiere(models.Model):
    nom = models.CharField(max_length=255)
    
    def __str__(self):
        return self.nom
    
# la classe Niveau  
class Niveau(models.Model):
    Licence_choix = [
        ('Licence 1', 'Licence 1'),
        ('Licence 2', 'Licence 2'),
        ('Licence 3', 'Licence 3'),
    ]
    nom = models.CharField(max_length=20, choices=Licence_choix, unique=True)
    filiere= models.ForeignKey(
        Filiere,
        on_delete=models.CASCADE,
        related_name='niveau'
    )
    
    def __str__(self):
        return self.nom
    
########   
class Matiere(models.Model):
    nom = models.CharField(max_length=255)
    filiere = models.ForeignKey(
        Filiere,
        on_delete=models.CASCADE,
        related_name='matieres'
    )
    
    def __str__(self):
        return self.nom

    