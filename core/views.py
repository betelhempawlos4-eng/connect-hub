from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db.models import Q, Count, Max
from django.utils import timezone

from .models import (
    Profile, Post, Like, Comment, Follow,
    Notification, Message, Bookmark, Share
)


@login_required
def home(request):
    following_ids = Follow.objects.filter(
        follower=request.user
    ).values_list("following_id", flat=True)

    posts = Post.objects.filter(
        Q(author=request.user) | Q(author_id__in=following_ids)
    ).select_related("author").prefetch_related(
        "likes", "comments__user", "bookmarks"
    )

    suggestions = User.objects.exclude(
        id=request.user.id
    ).exclude(
        id__in=following_ids
    ).annotate(
        followers_count=Count("followers")
    ).order_by("-followers_count")[:5]

    return render(request, "core/home.html", {
        "posts": posts,
        "suggestions": suggestions,
        "following_count": Follow.objects.filter(
            follower=request.user
        ).count(),
    })


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            Profile.objects.get_or_create(user=user)
            login(request, user)
            messages.success(request, "Welcome to ConnectHub!")
            return redirect("home")
    else:
        form = UserCreationForm()

    return render(request, "core/register.html", {"form": form})


@login_required
def create_post(request):
    if request.method == "POST":
        content = request.POST.get("content", "").strip()
        image = request.FILES.get("image")

        if not content and not image:
            messages.error(request, "Write something or add an image.")
            return redirect("home")

        if len(content) > 2000:
            messages.error(request, "Your post is too long.")
            return redirect("home")

        Post.objects.create(
            author=request.user,
            content=content,
            image=image
        )
        messages.success(request, "Your post has been published!")

    return redirect("home")


@login_required
@require_POST
def toggle_like(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    like, created = Like.objects.get_or_create(
        user=request.user,
        post=post
    )

    if created and post.author != request.user:
        Notification.objects.create(
            recipient=post.author,
            actor=request.user,
            notification_type="like",
            post=post
        )
    elif not created:
        like.delete()

    return redirect(request.META.get("HTTP_REFERER", "home"))


@login_required
@require_POST
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    content = request.POST.get("content", "").strip()

    if content and len(content) <= 1000:
        Comment.objects.create(
            user=request.user,
            post=post,
            content=content
        )

        if post.author != request.user:
            Notification.objects.create(
                recipient=post.author,
                actor=request.user,
                notification_type="comment",
                post=post
            )

    return redirect(request.META.get("HTTP_REFERER", "home"))


@login_required
@require_POST
def toggle_follow(request, user_id):
    target = get_object_or_404(User, id=user_id)

    if target == request.user:
        messages.error(request, "You cannot follow yourself.")
        return redirect("home")

    follow, created = Follow.objects.get_or_create(
        follower=request.user,
        following=target
    )

    if created:
        Notification.objects.create(
            recipient=target,
            actor=request.user,
            notification_type="follow"
        )
    else:
        follow.delete()

    return redirect(request.META.get("HTTP_REFERER", "home"))


@login_required
def profile(request, username):
    profile_user = get_object_or_404(User, username=username)
    user_profile, unused = Profile.objects.get_or_create(
        user=profile_user
    )

    posts = Post.objects.filter(
        author=profile_user
    ).select_related("author")

    is_following = Follow.objects.filter(
        follower=request.user,
        following=profile_user
    ).exists()

    return render(request, "core/profile.html", {
        "profile_user": profile_user,
        "user_profile": user_profile,
        "posts": posts,
        "is_following": is_following,
        "followers_count": Follow.objects.filter(
            following=profile_user
        ).count(),
        "following_count": Follow.objects.filter(
            follower=profile_user
        ).count(),
    })


@login_required
def edit_profile(request):
    user_profile, unused = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == "POST":
        request.user.first_name = request.POST.get(
            "first_name", ""
        ).strip()[:150]

        request.user.last_name = request.POST.get(
            "last_name", ""
        ).strip()[:150]

        request.user.save()

        user_profile.bio = request.POST.get("bio", "").strip()
        user_profile.headline = request.POST.get(
            "headline", ""
        ).strip()[:150]
        user_profile.location = request.POST.get(
            "location", ""
        ).strip()[:100]
        user_profile.website = request.POST.get(
            "website", ""
        ).strip()

        if request.FILES.get("avatar"):
            user_profile.avatar = request.FILES["avatar"]

        if request.FILES.get("cover_image"):
            user_profile.cover_image = request.FILES["cover_image"]

        user_profile.save()

        messages.success(request, "Your profile was updated.")
        return redirect("profile", username=request.user.username)

    return render(request, "core/edit_profile.html", {
        "user_profile": user_profile
    })


@login_required
def notifications(request):
    items = Notification.objects.filter(
        recipient=request.user
    ).select_related("actor", "post")

    items.filter(is_read=False).update(is_read=True)

    return render(request, "core/notifications.html", {
        "notifications": items
    })


@login_required
def discover(request):
    query = request.GET.get("q", "").strip()

    users = User.objects.exclude(id=request.user.id)

    if query:
        users = users.filter(
            Q(username__icontains=query) |
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query)
        )

    users = users.annotate(
        followers_count=Count("followers")
    ).order_by("-followers_count")

    return render(request, "core/discover.html", {
        "users": users,
        "query": query
    })


@login_required
@require_POST
def delete_post(request, post_id):
    post = get_object_or_404(
        Post, id=post_id, author=request.user
    )
    post.delete()
    messages.success(request, "Your post was deleted.")
    return redirect("home")


@login_required
@require_POST
def edit_post(request, post_id):
    post = get_object_or_404(
        Post, id=post_id, author=request.user
    )

    content = request.POST.get("content", "").strip()
    image = request.FILES.get("image")

    if not content and not image and not post.image:
        messages.error(request, "A post cannot be completely empty.")
        return redirect("home")

    if len(content) > 2000:
        messages.error(request, "Your post is too long.")
        return redirect("home")

    post.content = content

    if image:
        post.image = image

    post.save()

    messages.success(request, "Post updated.")
    return redirect("home")


@login_required
@require_POST
def toggle_bookmark(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    bookmark, created = Bookmark.objects.get_or_create(
        user=request.user,
        post=post
    )

    if not created:
        bookmark.delete()
        messages.success(request, "Post removed from saved posts.")
    else:
        messages.success(request, "Post saved successfully.")

    return redirect(request.META.get("HTTP_REFERER", "home"))


@login_required
def saved_posts(request):
    bookmarks = Bookmark.objects.filter(
        user=request.user
    ).select_related(
        "post", "post__author"
    ).prefetch_related("post__likes", "post__comments")

    return render(request, "core/saved_posts.html", {
        "bookmarks": bookmarks
    })


@login_required
@require_POST
def share_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    Share.objects.create(
        user=request.user,
        post=post
    )

    messages.success(request, "Post shared to your activity.")

    return redirect("home")


@login_required
def messages_inbox(request):
    conversations = Message.objects.filter(
        Q(sender=request.user) | Q(recipient=request.user)
    ).values(
        "sender_id", "recipient_id"
    ).annotate(
        latest_message=Max("created_at")
    ).order_by("-latest_message")

    partner_ids = set()

    for conversation in conversations:
        partner_ids.add(
            conversation["sender_id"]
            if conversation["sender_id"] != request.user.id
            else conversation["recipient_id"]
        )

    partners = User.objects.filter(
        id__in=partner_ids
    )

    return render(request, "core/messages.html", {
        "partners": partners
    })


@login_required
def conversation(request, username):
    other_user = get_object_or_404(
        User, username=username
    )

    if other_user == request.user:
        messages.error(request, "You cannot message yourself.")
        return redirect("messages")

    conversation_messages = Message.objects.filter(
        Q(sender=request.user, recipient=other_user) |
        Q(sender=other_user, recipient=request.user)
    ).select_related("sender", "recipient")

    if request.method == "POST":
        content = request.POST.get("content", "").strip()

        if not content:
            messages.error(request, "Write a message first.")
        elif len(content) > 5000:
            messages.error(request, "Your message is too long.")
        else:
            Message.objects.create(
                sender=request.user,
                recipient=other_user,
                content=content
            )

            if other_user != request.user:
                Notification.objects.create(
                    recipient=other_user,
                    actor=request.user,
                    notification_type="message"
                )

        return redirect(
            "conversation", username=other_user.username
        )

    conversation_messages.filter(
        recipient=request.user,
        is_read=False
    ).update(is_read=True)

    return render(request, "core/conversation.html", {
        "other_user": other_user,
        "conversation_messages": conversation_messages
    })
