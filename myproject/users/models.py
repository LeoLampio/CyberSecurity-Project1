from django.db import models
from django.contrib.auth.hashers import make_password, check_password

# Create your models here.


class User(models.Model):
  username = models.CharField(max_length=200, unique=True)
  password = models.CharField(max_length=200)

  def __str__(self):
    return self.username

  def save(self, *args, **kwargs):
    self.password = make_password(self.password)
    super().save(*args, **kwargs)

  def is_password_correct(self, raw_password):
    return check_password(raw_password, self.password)