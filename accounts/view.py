from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import UserProfile , Location
from .forms import ImageUploadForm ,UserImageUploadForm
from interest.models import Interest_person , Interest , Goals_person
from accounts.models import  User_image , follow_user
from lang.models import  user_lang_fluent, user_lang_learn



def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        print(username)
        print(password)
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Login successful!')
            return redirect('user_community') #redirect('/chat/kishan/')
        else:
            messages.error(request, 'Invalid email or password. Please try again.')
    if request.user.is_authenticated:
        return redirect('user_community')
    return render(request,'accounts/login.html')


@login_required
def logout_page(request):
    logout(request)  
    messages.success(request, 'You have been logged out successfully.') 
    return redirect('/')


def signup_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        username = request.POST.get('username')
        password1 = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        # Check if passwords match
        if password1 != confirm_password:
            messages.error(request, 'Passwords do not match. Please try again.')
            return render(request, 'accounts/signup.html')

        # Check if email is already taken
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email is already in use. Please try another.')
            return render(request, 'accounts/signup.html')

        # Create the new user
        user = User.objects.create_user(username=username, 
                                        email=email,
                                        password=password1
                                        )
        #user.save()
        user_id = User.objects.get(email=email)
        print(user_id.id)
        #user_id = id_.id
        user_profile = UserProfile.objects.create(user =user_id)
        user_profile.save()
        messages.success(request, 'Signup successful! You can now log in.')
        return redirect('login')
    if request.user.is_authenticated:
        return redirect('home') #todo: pass usename
    return render(request, 'accounts/signup.html')

@login_required
def profile(request):
    user_info = User.objects.get(id=request.user.id)
    Profile_info = UserProfile.objects.get(user=request.user.id)
    print(Profile_info.profile_image,'-------')
    content = {
        'user_info': user_info,
        'Profile_info': Profile_info

    }
    return render(request,'accounts/profile.html' , context=content)


@login_required
def profile_user(request):
    user_info = User.objects.get(id=request.user.id)
    user_profile = UserProfile.objects.get(user =request.user.id)
    user_interest_ = Interest_person.objects.filter(user=request.user.id, is_interest=True)
    user_goals_ = Goals_person.objects.filter(user=request.user.id, is_goals=True)
    user_image_ = User_image.objects.filter(user=request.user.id)
    user_fluent = user_lang_fluent.objects.filter(user=request.user.id, is_visibel=True)
    user_learn = user_lang_learn.objects.filter(user=request.user.id, is_visibel=True)

    # following user and follow me

    follow_me = follow_user.objects.filter( receiver_follow = request.user.id ,  is_follow=True).count()
    following = follow_user.objects.filter(sender_follow = request.user.id ,  is_follow=True).count()


    content = {
        'user_info': user_info,
        'user_interest_':user_interest_ ,
        'user_goals_' :user_goals_ ,
        'user_image_' :user_image_ ,
        'user_fluent':user_fluent,
        'user_learn':user_learn ,
        'user_profile':user_profile ,
        'follow_me':follow_me ,
        'following':  following

    }
    return render(request, 'accounts/profile_user.html', context=content)


@login_required
def profile_image(request):
    print('*' * 50)
    user_ = UserProfile.objects.get(user =request.user.id )
    form = ImageUploadForm(instance=user_)

    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES ,  instance=user_)
        if form.is_valid():
            form.save()
            return redirect('profile')


    return render(request, 'accounts/update_image.html', {'form': form , 'user_':user_})

@login_required
def user_image_load(request):
    print('*' * 50)
    user_ = User_image.objects.get(user =request.user.id )
    form = UserImageUploadForm(instance=user_)

    if request.method == 'POST':
        form = UserImageUploadForm(request.POST, request.FILES ,  instance=user_)
        if form.is_valid():
            form.save()
            return redirect('profile_user')


    return render(request, 'accounts/update_user_image.html', {'form': form , 'user_':user_})

@login_required
def upload_file(request):
    print('*' * 50)
    #############  virable
    about = None
    profile_image = None
    location = None
    birthday = None


    ### get date cross by post
    if 'fabout' in request.POST:
        about = request.POST['fabout']
    else:
        messages.error(request, 'Error in about')

    if 'imageUpload' in request.POST:
        profile_image = request.POST['imageUpload']
    else:
        messages.error(request, 'Error in profile_image')

    if 'flocation' in request.POST:
        location = request.POST['flocation']
    else:
        messages.error(request, 'Error in location')

    if 'fbirthday' in request.POST:
        birthday = request.POST['fbirthday']
    else:
        messages.error(request, 'Error in birthday')

    # check the values
    if about or profile_image or location :
        user = User.objects.get(id=request.user.id)
        location = Location.objects.get(id=location)
        UserProfile.objects.filter(user=request.user.id).update(
            about=about,
            #profile_image=profile_image,
            date_birthday=birthday ,
            location=location
        )
        #UserProfile.save()
        messages.success(request, 'suecess to sing user')
        return redirect('profile')
        # pass

    else:
        messages.error(request, 'check the fildes')

    user_profile = UserProfile.objects.get(user = request.user.id)
    #user_profile = UserProfile.objects.filter(user=request.user.id)
    location = Location.objects.filter(is_enabled =True)
    print(user_profile.date_birthday)
    return render(request, 'accounts/update_details.html', {
        'user_profile': user_profile ,
        'location' :location
        })

# follow user
def send_cancel_follow(request , foll):

    user_send = User.objects.get(id = request.user.id)
    user_reciev = User.objects.get(id = foll)

    user_follow = follow_user.objects.filter(sender_follow=user_send, receiver_follow=user_reciev)

    #if request.method == 'POST':
    if user_follow :
        obj = follow_user.objects.filter(sender_follow=user_send, receiver_follow=user_reciev)
        if obj.is_follow  :
            obj.is_follow = False
            obj.save()
        else:
            obj.is_follow = True
            obj.save()
    else :

        user_follow__ = follow_user.objects.create(
            sender_follow=user_send,
            receiver_follow = user_reciev ,
            is_follow = True

        )
        user_follow__.save()

    return redirect('profile_community' , foll)