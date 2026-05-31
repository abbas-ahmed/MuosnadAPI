from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Interest(models.Model):
    name_interest = models.CharField(max_length=150, unique=True )
    icon_interest = models.CharField(  max_length=1000 )
    is_enabel = models.BooleanField(default=True)


class Interest_person(models.Model):
    user = models.ForeignKey(User, related_name="user_id", on_delete=models.CASCADE)
    interest = models.ForeignKey(Interest, related_name="interest_id", on_delete=models.CASCADE)
    is_interest =  models.BooleanField(default=False)




class Goals(models.Model):
    name_Goals = models.CharField(max_length=150, unique=True )
    icon_Goals = models.CharField(  max_length=1000 )
    is_enabel = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name_Goals}' user"


class Goals_person(models.Model):
    user = models.ForeignKey(User, related_name="user_id_goals", on_delete=models.CASCADE)
    goals = models.ForeignKey(Goals, related_name="_goals_id", on_delete=models.CASCADE)
    is_goals =  models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username}'s Goals is  {self.goals.name_Goals}"