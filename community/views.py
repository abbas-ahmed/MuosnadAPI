from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.db.models import Q
####### get all serializers
from interest.serializers import  InterestSerializer , Interest_personSerializer , GoalsSerializer ,Goals_personSerializer
from accounts.serializers import UserInfoSerializer  , UserImageSerializer , follow_userSerializer
from lang.serializers import  LangsSerializer , user_lang_fluentSerializer , user_lang_learnSerializer
from .serializers import CommunitySerializer

# get all tabels from date base
from interest.models import Interest_person, Goals_person
from lang.models import user_lang_fluent, user_lang_learn
from accounts.models import UserProfile, User_image, follow_user

#from .models import Message
from django.db.models import Q

# Create your views here.



@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_all_community(request):

    print('--------------- in function user all community ')
    #user_community = UserProfile.objects.exclude(user='101')
    user_community = UserProfile.objects.exclude(user=request.user)
    uersInfo_community = CommunitySerializer(user_community, many=True)
    user_lang_fluent = user_lang_fluentSerializer(user_community, many=True)
    user_lang_learn = user_lang_learnSerializer(user_community, many=True)
    print(uersInfo_community)
    return Response( uersInfo_community.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def view_user_profile_community(request , pk):

    user_ = UserProfile.objects.get(user = pk)
    uersInfo_community = UserInfoSerializer(user_, many=False)

    user_interest_ = Interest_person.objects.filter(user=pk, is_interest=True)
    user_interest = Interest_personSerializer(user_interest_ , many=True)

    user_goals_ = Goals_person.objects.filter(user=pk, is_goals=True)
    user_goals = Goals_personSerializer(user_goals_, many=True)

    user_image_ = User_image.objects.filter(user=pk)
    user_image = UserImageSerializer(user_image_, many=True)

    user_fluent_ = user_lang_fluent.objects.filter(user=pk, is_visibel=True)
    user_fluent = user_lang_fluentSerializer(user_fluent_, many=True)

    user_learn_ = user_lang_learn.objects.filter(user=pk, is_visibel=True)
    user_learn = user_lang_learnSerializer(user_learn_, many=True)


    # following user and follow me

    follow_me = follow_user.objects.filter(receiver_follow=pk, is_follow=True).count()
    following = follow_user.objects.filter(sender_follow=pk, is_follow=True).count()

    return Response({
                      'uersInfo_community': uersInfo_community.data,
                      'user_interest':user_interest.data ,
                      'user_goals': user_goals.data ,
                      'user_image': user_image.data ,
                      'user_fluent': user_fluent.data ,
                      'user_learn': user_learn.data ,
                      'follow_me': follow_me,
                      'following': following
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def view_Followers_Following(request):

     #follower = follow_user.objects.filter(sender_follow=request.user.id, is_follow=True)
     #following = follow_user.objects.filter(receiver_follow=request.user.id, is_follow=True)
     #user_profile = UserProfile.objects.filter(user__in=[i.receiver_follow for i in follower])
     #user_profile = UserProfile.objects.filter(user__in=[i.sender_follow for i in following])

     follow_user_ = follow_user.objects.filter(
                                               Q(sender_follow =request.user) | Q(receiver_follow =request.user))
     follow_userSerializer_ = follow_userSerializer(follow_user_ , many=True)
     return Response({
                      'follow_userSerializer_': follow_userSerializer_.data,
                     })

