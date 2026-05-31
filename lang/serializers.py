from rest_framework import serializers
from django.contrib.auth.models import User

from .models import Langs , user_lang_fluent , user_lang_learn




class LangsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Langs
        fields =  "__all__"

class user_lang_fluentSerializer(serializers.ModelSerializer):
    Lang_fluent = LangsSerializer()

    class Meta:
        model = user_lang_fluent
        fields = "__all__" # ('address_one', 'address_two', 'cityName', 'stateName' ,'postCode' ,'user')


class user_lang_learnSerializer(serializers.ModelSerializer):
    Lang_learn = LangsSerializer()

    class Meta:
        model = user_lang_learn
        fields = "__all__"

