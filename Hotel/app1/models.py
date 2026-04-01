from django.db import models

# Create your models here.
#table-definition -- schema definition
class Recipe(models.Model):
    recipe_name = models.CharField(max_length=100)
    ingredients = models.CharField(max_length=100)
    instruction = models.TextField()
    image = models.ImageField(upload_to='images/')
    cuisine = models.CharField(max_length=100)
    meal_type = models.CharField(max_length=100)

    def __str__(self):
        return self.recipe_name

from django.contrib.auth.models import User

class Review(models.Model):
     rating= models.IntegerField(max_length=100)
     comment= models.TextField()
     recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE,)
     user=models.ForeignKey(User,on_delete=models.CASCADE)

     def __str__(self):
        return str(self.rating)



