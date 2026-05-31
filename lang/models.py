from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Langs(models.Model):
    name_Langs = models.CharField(max_length=150, unique=True )
    icon_flag_Langs = models.CharField(  max_length=1000 )
    is_enabled = models.BooleanField(default=True)


    def __str__(self):
        return f"{self.name_Langs} "


class user_lang_fluent(models.Model):
    user = models.ForeignKey(User, related_name="user_fluent_id", on_delete=models.CASCADE)
    Lang_fluent = models.ForeignKey(Langs, related_name="lang_fluent_id", on_delete=models.CASCADE)
    is_visibel =  models.BooleanField(default=False)

    def __str__(self):
        return f"{self.Lang_fluent.name_Langs} "

class user_lang_learn(models.Model):
    level = {
        1: 'A1',
        2: 'A2',
        3: 'B1',
        4: 'B2',
        5: 'C1',

    }
    user = models.ForeignKey(User, related_name="user_learn_id", on_delete=models.CASCADE)
    Lang_learn = models.ForeignKey(Langs, related_name="lang_learn_id", on_delete=models.CASCADE)
    lang_level = models.IntegerField(default=1 ,choices=level)
    is_visibel = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.Lang_learn.name_Langs} "