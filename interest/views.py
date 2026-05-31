from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated

from django.db.models import Q
from accounts.models import UserProfile
from django.shortcuts import render
from .models import Interest_person , Interest , Goals , Goals_person


# get all serializer
from .serializers import  Interest_personSerializer  , InterestSerializer ,GoalsSerializer , Goals_personSerializer

# Create your views here.


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_all_interest(request ):
    all_interest_ = Interest.objects.filter( is_enabel = True)
    all_interest = InterestSerializer(all_interest_, many=True)
    return Response({
                     'all_interest':all_interest.data
                    })

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_user_interest(request ):
    all_interest_ = Interest.objects.filter(is_enabel=True)
    all_interest = InterestSerializer(all_interest_, many=True)

    user_interest_ = Interest_person.objects.filter(user=request.user.id , is_interest = True)
    user_interest = Interest_personSerializer(user_interest_ , many=True)
    return Response({
                     'user_interest': user_interest.data,
                      'all_interest': all_interest.data
                    })



@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def create_update_interest(request):

    intere =int( request.data['selected_items'] )
    print('-'*50, intere)
    #for intere_id in intere:
    user_interest = Interest_person.objects.filter(user=request.user.id , interest = intere)
    user_id = User.objects.get(id = request.user.id)

    if user_interest :
        obj = Interest_person.objects.get(user=request.user.id, interest=intere)
        if obj.is_interest  :
            obj.is_interest = False
            obj.save()
        else:
            obj.is_interest = True
            obj.save()
    else :
        interest_ = Interest.objects.get(id=intere)
        user_interest_ = Interest_person.objects.create(
            user=user_id,
            interest = interest_ ,
            is_interest = True
        )
        user_interest_.save()

    return Response({
        'Done interste'
    })


    #return render(request, 'interest/update_interest.html' , context=content)


###############################################



@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_all_goals(request ):

    user_goals_ = Goals_person.objects.filter(user=request.user.id , is_goals = True)
    user_goals =Goals_personSerializer(user_goals_ , many=True)
    return Response({
        'user_goals': user_goals.data,
    })

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_user_goals(request ):
    all_goals_ = Goals.objects.filter(is_enabel=True)
    all_goals = GoalsSerializer(all_goals_, many=True)

    user_goals_ = Goals_person.objects.filter(user=request.user.id, is_goals=True)
    user_goals = Goals_personSerializer(user_goals_, many=True)
    return Response({
                     'user_goals': user_goals.data,
                      'all_goals': all_goals.data
                    })


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def create_update_goals(request):
    goal = int(request.data['selected_items'])
    user_goals = Goals_person.objects.filter(user=request.user.id , goals = goal)
    user_id = User.objects.get(id = request.user.id)

    #if request.method == 'POST':
    if user_goals :
        obj = Goals_person.objects.get(user=request.user.id, goals=goal)
        if obj.is_goals  :
            obj.is_goals = False
            obj.save()
        else:
            obj.is_goals = True
            obj.save()
    else :
        goals_ = Goals.objects.get(id=goal)
        user_goals_ = Goals_person.objects.create(
            user=user_id,
            goals = goals_ ,
            is_goals = True
        )
        user_goals_.save()

    return Response({
        'Done Goagls'
    })