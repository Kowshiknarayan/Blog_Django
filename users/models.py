# first process in users
from django.db import models
from django.contrib.auth.models import User

class RegisterModel(User):
    phone_no = models.PositiveBigIntegerField()