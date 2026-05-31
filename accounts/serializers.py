from rest_framework import serializers
from django.contrib.auth.models import User

from lang.serializers import  LangsSerializer ,user_lang_fluentSerializer , user_lang_learnSerializer
from interest.serializers import  Goals_personSerializer , Interest_personSerializer

from interest.models import Interest_person, Goals_person
from lang.models import user_lang_fluent, user_lang_learn
from .models import UserProfile, User_image, follow_user, Location


class SingUpSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id','first_name','last_name', 'email', 'password')  #"__all__"

        extra_kwargs = {
            'first_name': {'required':True ,'allow_blank':False},
            'last_name' : {'required':True ,'allow_blank':False},
            'email' : {'required':True ,'allow_blank':False},
            'password' : {'required':True ,'allow_blank':False,'min_length':8}
        }

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id','first_name','last_name', 'email', 'username') # "__all__"

#follow_user

class follow_userSerializer(serializers.ModelSerializer):
    sender_follow = UserSerializer()
    receiver_follow = UserSerializer()
    class Meta:
        model = follow_user
        fields = "__all__" # ('sender_follow', 'timestamp', 'is_follow', 'stateName' )


class locationSerializer(serializers.ModelSerializer):

    class Meta:
        model = Location
        fields = "__all__" # ('sender_follow', 'timestamp', 'is_follow', 'stateName' )

class UserImageSerializer(serializers.ModelSerializer):
    #user = UserSerializer()

    class Meta:
        model = User_image
        fields = "__all__" # ('address_one', 'address_two', 'cityName', 'stateName' ,'postCode' ,'user')


class UserInfoSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    lang_mother = LangsSerializer()
    location = locationSerializer()
    fluent_ = serializers.SerializerMethodField()
    learn_ = serializers.SerializerMethodField()
    image_ = serializers.SerializerMethodField()
    interest_ = serializers.SerializerMethodField()
    goals_ = serializers.SerializerMethodField()
    followers_ = serializers.SerializerMethodField()
    following_ = serializers.SerializerMethodField()

    class Meta:
        model = UserProfile
        fields = ('id' ,
        'user', 'about', 'lang_mother', 'profile_image', 'location', 'date_birthday', 'fluent_', 'learn_', 'image_',
        'interest_', 'goals_', 'followers_', 'following_')  # "__all__"  #

    def get_fluent_(self, obj):
        # obj هو UserProfile
        # مثال 2: إذا كان هناك علاقة ManyToMany
        fluent_items = user_lang_fluent.objects.filter(user=obj.user)
        return user_lang_fluentSerializer(fluent_items, many=True).data

    def get_learn_(self, obj):
        # obj هو UserProfile
        # مثال 2: إذا كان هناك علاقة ManyToMany
        learn_items = user_lang_learn.objects.filter(user=obj.user)
        return user_lang_learnSerializer(learn_items, many=True).data

    def get_image_(self, obj):
        # obj هو UserProfile
        # مثال 2: إذا كان هناك علاقة ManyToMany
        image_items = User_image.objects.filter(user=obj.user)
        return UserImageSerializer(image_items, many=True).data

    def get_interest_(self, obj):
        # obj هو UserProfile
        # مثال 2: إذا كان هناك علاقة ManyToMany
        interest_items = Interest_person.objects.filter(user=obj.user)
        return Interest_personSerializer(interest_items, many=True).data

    def get_goals_(self, obj):
        # obj هو UserProfile
        # مثال 2: إذا كان هناك علاقة ManyToMany
        goals_items = Goals_person.objects.filter(user=obj.user)
        return Goals_personSerializer(goals_items, many=True).data

    def get_followers_(self, obj):
        follow_me = follow_user.objects.filter(receiver_follow=obj.user.id, is_follow=True).count()
        return follow_me

    def get_following_(self, obj):
        following = follow_user.objects.filter(sender_follow=obj.user.id, is_follow=True).count()
        return following


