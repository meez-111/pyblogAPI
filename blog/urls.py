from django.urls import path
from . import views

urlpatterns = [
    path("register_user/", views.register_user, name="register_user"),
    path("update_user_profile/", views.update_user_profile, name="update_user_profile"),
    path("create_blog/", views.create_blog, name="create_blog"),
    path("blogs_list/", views.blogs_list, name="blogs_list"),
    path("user_blogs_list/", views.user_blogs_list, name="user_blogs_list"),
    path("update_blog/<int:blog_id>/", views.update_blog, name="update_blog"),
    path("delete_blog/<int:blog_id>/", views.delete_blog, name="delete_blog"),
]
