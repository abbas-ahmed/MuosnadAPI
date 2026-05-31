from django.contrib import admin
from .models import Langs , user_lang_learn,user_lang_fluent


# Register your models here.

admin.site.register(Langs)
admin.site.register(user_lang_fluent)
admin.site.register(user_lang_learn)
