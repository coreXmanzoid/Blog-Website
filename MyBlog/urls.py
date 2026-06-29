from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name= "index"),
    path("main-page", views.main_page, name="main_page"),
    path("signup/", views.signup, name="signup"),
    path("login", views.loginUser, name="login"),
    path("logout", views.logoutUser, name="logout"),
    path("delete-user", views.deleteUser, name="delete_user"),
    path("delete-blog/<int:blog_id>/", views.deleteBlog, name="delete_blog"),
    path("create-blog", views.create_blog, name='create_blog'),
    path("about", views.about, name="about"),
    path("contact", views.contact, name="contact"),
    path("profile", views.profile, name="profile"),
]
