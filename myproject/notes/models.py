import datetime

from django.utils import timezone
from django.db import models
from users.models import User

# Create your models here.

class Note(models.Model):
  owner = models.ForeignKey(User, on_delete=models.CASCADE)
  title = models.CharField(max_length=200)
  desc = models.CharField(max_length=1000)
  add_date = models.DateTimeField("date added")

  def __str__(self):
    return self.title

  def was_added_today(self):
    return self.add_date.date() == timezone.now().date()

