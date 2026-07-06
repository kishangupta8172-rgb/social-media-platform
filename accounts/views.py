from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ProfileForm, RegistrationForm
from .models import Profile
from posts.models import Follow, Post


def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Account created successfully. Please log in.')
            return redirect('login')
    else:
        form = RegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def edit_profile(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully.')
            return redirect('profile', username=request.user.username)
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'accounts/edit_profile.html', {'form': form})


@login_required
def settings_view(request):
    return render(request, 'accounts/settings.html')


def profile_view(request, username):
    user = get_object_or_404(User, username=username)
    profile = user.profile
    posts = Post.objects.filter(author=user)
    is_following = False
    if request.user.is_authenticated:
        is_following = Follow.objects.filter(follower=request.user, followed=user).exists()
    return render(request, 'accounts/profile.html', {
        'profile_user': user,
        'profile': profile,
        'posts': posts,
        'is_following': is_following,
    })


@login_required
def follow_toggle(request, username):
    target = get_object_or_404(User, username=username)
    if target == request.user:
        messages.info(request, 'You cannot follow yourself.')
        return redirect('profile', username=username)
    relation = Follow.objects.filter(follower=request.user, followed=target)
    if relation.exists():
        relation.delete()
        request.user.profile.update_counts()
        target.profile.update_counts()
        messages.success(request, 'Unfollowed successfully.')
    else:
        Follow.objects.create(follower=request.user, followed=target)
        request.user.profile.update_counts()
        target.profile.update_counts()
        messages.success(request, 'Followed successfully.')
    return redirect('profile', username=username)


def followers_list(request, username):
    user = get_object_or_404(User, username=username)
    followers = [item.follower for item in Follow.objects.filter(followed=user)]
    return render(request, 'accounts/followers.html', {'profile_user': user, 'followers': followers})


def following_list(request, username):
    user = get_object_or_404(User, username=username)
    following = [item.followed for item in Follow.objects.filter(follower=user)]
    return render(request, 'accounts/following.html', {'profile_user': user, 'following': following})
