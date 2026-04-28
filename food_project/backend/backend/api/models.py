from djongo import models

# User Model
class User(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    role = models.CharField(max_length=20)  # restaurant / ngo

    def __str__(self):
        return self.username


# Food Model
class Food(models.Model):
    restaurant_name = models.CharField(max_length=100)
    food_name = models.CharField(max_length=100)
    quantity = models.IntegerField()
    location = models.CharField(max_length=200)
    status = models.CharField(max_length=20, default="available")

    def __str__(self):
        return self.food_name