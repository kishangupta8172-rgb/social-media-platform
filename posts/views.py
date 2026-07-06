from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import CommentForm, PostForm
from .models import Comment, Follow, Like, Post


@login_required
def home(request):
    followed_users = [follow.followed for follow in Follow.objects.filter(follower=request.user)]
    posts = Post.objects.filter(author__in=followed_users + [request.user]).order_by('-created_at')
    return render(request, 'posts/home.html', {'posts': posts, 'comment_form': CommentForm()})


@login_required
def explore(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'posts/explore.html', {'posts': posts})


@login_required
def search(request):
    query = request.GET.get('q', '')
    users = []
    posts = []
    if query:
        from django.contrib.auth.models import User
        users = User.objects.filter(username__icontains=query)
        posts = Post.objects.filter(caption__icontains=query)
    return render(request, 'posts/search.html', {'query': query, 'users': users, 'posts': posts})


@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Post created successfully.')
            return redirect('home')
    else:
        form = PostForm()
    return render(request, 'posts/create_post.html', {'form': form})


@login_required
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.all()
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            messages.success(request, 'Comment added.')
            return redirect('post_detail', pk=pk)
    else:
        form = CommentForm()
    liked = Like.objects.filter(post=post, user=request.user).exists()
    return render(request, 'posts/post_detail.html', {'post': post, 'comments': comments, 'form': form, 'liked': liked})


@login_required
def edit_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        messages.error(request, 'You can only edit your own posts.')
        return redirect('home')
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post updated successfully.')
            return redirect('post_detail', pk=pk)
    else:
        form = PostForm(instance=post)
    return render(request, 'posts/edit_post.html', {'form': form, 'post': post})


@login_required
def delete_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        messages.error(request, 'You can only delete your own posts.')
        return redirect('home')
    post.delete()
    messages.success(request, 'Post deleted.')
    return redirect('home')


@login_required
def like_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    like = Like.objects.filter(post=post, user=request.user)
    if like.exists():
        like.delete()
        messages.success(request, 'Like removed.')
    else:
        Like.objects.create(post=post, user=request.user)
        messages.success(request, 'Post liked.')
    return redirect(request.META.get('HTTP_REFERER', 'home'))


@login_required
def delete_comment(request, pk, comment_id):
    comment = get_object_or_404(Comment, pk=comment_id, post_id=pk)
    if comment.author != request.user:
        messages.error(request, 'You can only delete your own comments.')
    else:
        comment.delete()
        messages.success(request, 'Comment deleted.')
    return redirect('post_detail', pk=pk)
