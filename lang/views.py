from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.db.models import Q

from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
# get all Tabels from database
from accounts.models import UserProfile
from lang.models import  Langs , user_lang_fluent , user_lang_learn

# get all serializer
from .serializers import  LangsSerializer ,user_lang_fluentSerializer ,user_lang_learnSerializer
# Create your views here.


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def lang_view(request):

    all_lang_ = Langs.objects.all()
    all_lang= LangsSerializer(all_lang_ , many = True)

    fluent_lang_  = user_lang_fluent.objects.filter (user=request.user , is_visibel = True)
    fluent_lang =user_lang_fluentSerializer (fluent_lang_ , many=True)

    lang_learn_ = user_lang_learn.objects.filter(user=request.user, is_visibel=True)
    lang_learn = user_lang_learnSerializer(lang_learn_, many=True)

   # print(Profile_info.profile_image,'-------')
    return Response({
        'all_lang': all_lang.data,
        'fluent_lang': fluent_lang.data ,
        'lang_learn': lang_learn.data
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_all_fluent_learn(request ):

    native_lang = UserProfile.objects.get(user=request.user )

    user_lang_fluent_ = user_lang_fluent.objects.filter( user=request.user, is_visibel=True)

    user_lang_learn_ = user_lang_learn.objects.filter(user=request.user, is_visibel=True)
    #user_lang_fluen = Langs.objects.exclude(id__in=[i.Lang_fluent.id for i in user_lang_fluent_], is_enabled=True)
    #user_lang_fluent_ = user_lang_fluent.objects.exclude(Lang_fluent = native_lang.lang_mother , user=request.user.id, is_visibel=True)
    all_lang_ = Langs.objects.exclude(
                        Q(id__in=[i.Lang_fluent.id for i in user_lang_fluent_]) |
                        Q(id=native_lang.lang_mother.id) |
                        Q(id__in=[i.Lang_learn.id for i in user_lang_learn_])
                      )
    print(all_lang_)
    all_lang = LangsSerializer(all_lang_, many=True)
    print(all_lang)
    if  all_lang is None:
        print('#'*50 , 'not data in fluent ')
        all_lang_ = Langs.objects.all()
        all_lang = LangsSerializer(all_lang_, many=True)



    return Response({
                    'all_langTofluent': all_lang.data
                    }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def create_update_fluent(request ):

    lange_ = request.data['selected_items']
    print(lange_)
    for lang_id in lange_ :

        user_lange_fluent = user_lang_fluent.objects.filter(user=request.user , Lang_fluent= lang_id )
        user_id = User.objects.get(id = request.user.id)

        if user_lange_fluent :
            obj = user_lang_fluent.objects.get(user=request.user, Lang_fluent=lang_id)
            if obj.is_visibel  :
                obj.is_visibel = False
                obj.save()
            else:
                obj.is_visibel = True
                obj.save()
        else :
            fiuent_ = Langs.objects.get(id=lang_id)
            user_fiuent__ = user_lang_fluent.objects.create(
                user=user_id,
                Lang_fluent = fiuent_ ,
                is_visibel = True
            )
            user_fiuent__.save()

    return Response({'Done To create or update fluent Table'})

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_fluent(request , pk):
    lange_id = int(pk)
    print('-' * 50, lange_id)
    user_lange_fluent_ = user_lang_fluent.objects.get(user=request.user, id=lange_id)
    user_lange_fluent_.delete()

    return Response(
        {'message': 'Item deleted successfully'},
        status=status.HTTP_204_NO_CONTENT
    )


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def Learnlang_view(request):
    print(request.query_params.get('lang_id'), '-------')

    lange_id = request.query_params.get('lang_id')
    lang_learn_ = user_lang_learn.objects.get(user=request.user , id =lange_id ,  is_visibel=True)
    lang_learn = user_lang_learnSerializer(lang_learn_, many=False)

    print(lang_learn,'-------')
    return Response({
        'lang_learn': lang_learn.data
    })

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def create_update_learn(request):

    lange_ = request.data['selected_items']

    for lang_id in lange_:
        user_lange_learn_ = user_lang_learn.objects.filter(user=request.user, Lang_learn=lang_id)
        user_id = User.objects.get(id=request.user.id)
        if user_lange_learn_ :
            obj = user_lang_learn.objects.get(user=request.user, Lang_learn=lang_id)
            if obj.is_visibel  :
                obj.is_visibel = False
                #obj.save()
            else:
                obj.is_visibel = True
                #obj.save()
        else :
            learn_ = Langs.objects.get(id=lang_id)
            user_learn__ = user_lang_learn.objects.create(
                user=user_id,
                Lang_learn = learn_ ,
                lang_level = 1 ,
                is_visibel = True
            )
            #user_learn__.save()

    return Response({'Done To create or update learn Table'})


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_learn(request):

    lange_id = request.data['lang_id']
    lange_level = request.data['lang_level']

    user_lange_learn_ = user_lang_learn.objects.get(user=request.user, id=lange_id)
    if user_lange_learn_ is not None :
        obj = user_lang_learn.objects.get(user=request.user, id=lange_id)

        if obj.is_visibel  :
            obj.lang_level = int(lange_level)
            obj.save()

        #user_learn__.save()

    return Response({'Done To create or update learn Table'})

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_learn(request , pk):
    lange_id = int(pk)
    print('-' * 50, lange_id)
    user_lange_learn_ = user_lang_learn.objects.get(user=request.user, id=lange_id)
    user_lange_learn_.delete()

    return Response(
        {'message': 'Item deleted successfully'},
        status=status.HTTP_204_NO_CONTENT
    )


