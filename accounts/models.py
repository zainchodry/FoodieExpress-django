from django.db import models
from django.contrib.auth.models import AbstractUser




class User(AbstractUser):
    phone = models.CharField(max_length=255, blank = True, null = True)




class Profile(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank = True)
    avatar = models.ImageField(upload_to='avatars/', blank = True, null = True)

    def __str__(self):
        return f"Profile({self.user.username})"
    


    