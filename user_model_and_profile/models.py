from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.


class CustomUser(AbstractUser):
    phone_number = models.IntegerField()
    address = models.CharField(max_length=100)
    profile_image = models.ImageField(upload_to="profile_images/", null=True, blank=True)


    def __str__(self):
        return f"{self.username} | {self.first_name} | {self.last_name} | {self.email}"
    




