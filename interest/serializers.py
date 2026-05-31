from rest_framework import serializers
from django.contrib.auth.models import User

from .models import Interest , Goals , Interest_person, Goals_person




class InterestSerializer(serializers.ModelSerializer):
    class Meta:
        model = Interest
        fields =  "__all__"

class Interest_personSerializer(serializers.ModelSerializer):
    interest = InterestSerializer()

    class Meta:
        model = Interest_person
        fields = "__all__" # ('address_one', 'address_two', 'cityName', 'stateName' ,'postCode' ,'user')


class GoalsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Goals
        fields =  "__all__"

class Goals_personSerializer(serializers.ModelSerializer):
    goals = GoalsSerializer()

    class Meta:
        model = Goals_person
        fields = "__all__"

