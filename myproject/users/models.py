from django.db import models
from django.contrib.auth.hashers import make_password, check_password

class User(models.Model):
  username = models.CharField(max_length=200, unique=True)
  password = models.CharField(max_length=200)

  def __str__(self):
    return self.username

  # FLAW 2: Identification and Authentication Failures (Storing Password in Plain Text)
  # - - comment this section to fix - -
  def is_password_correct(self, raw_password):
    return raw_password == self.password
  
  # FLAW 2 FIX
  # - - uncomment this section to fix - -
  # def save(self, *args, **kwargs):
  #   self.password = make_password(self.password)
  #   super().save(*args, **kwargs)

  # def is_password_correct(self, raw_password):
  #   return check_password(raw_password, self.password)


def hash_all_existing_users_passwords():
  all_users = User.objects.all()
  for u in all_users:
    u.save()
