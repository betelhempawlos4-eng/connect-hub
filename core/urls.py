from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.home, name="home"),

    # Authentication
    path("register/", views.register, name="register"),
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="core/login.html"
        ),
        name="login"
    ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),

    # Posts
    path("post/create/", views.create_post, name="create_post"),
    path("post/<int:post_id>/like/", views.toggle_like, name="toggle_like"),
    path("post/<int:post_id>/comment/", views.add_comment, name="add_comment"),
    path("post/<int:post_id>/delete/", views.delete_post, name="delete_post"),
    path("post/<int:post_id>/edit/", views.edit_post, name="edit_post"),
    path("post/<int:post_id>/bookmark/", views.toggle_bookmark, name="toggle_bookmark"),
    path("post/<int:post_id>/share/", views.share_post, name="share_post"),

    # Profiles and network
    path("profile/<str:username>/", views.profile, name="profile"),
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path("follow/<int:user_id>/", views.toggle_follow, name="toggle_follow"),
    path("discover/", views.discover, name="discover"),

    # Notifications
    path("notifications/", views.notifications, name="notifications"),

    # Saved posts
    path("saved/", views.saved_posts, name="saved_posts"),

    # Private messages
    path("messages/", views.messages_inbox, name="messages"),
    path(
        "messages/<str:username>/",
        views.conversation,
        name="conversation"
    ),
]
