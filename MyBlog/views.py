from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth import authenticate, login, logout
from django.db.models import Q
from django.contrib import messages
from .models import Blog, Comment

# Create your views here.
from django.contrib.auth import get_user_model

User = get_user_model()


def home(request):
    return render(request, "index.html")


def signup(request):
    if request.method == "POST":
        name = request.POST.get("name")
        username = request.POST.get("username")
        email = request.POST.get("email")
        contact = request.POST.get("contact")
        password = request.POST.get("password")
        dob = request.POST.get("date_of_birth")
        if not username or not email:
            messages.error(request, "Please Complete the form to signup")
            return redirect("signup")
        if User.objects.filter(Q(username=username) | Q(email=email)).exists():
            messages.error(request, "Username or Email already exists.")
            return redirect("signup")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            name=name,
            contact=contact,
            date_of_birth=dob,
        )
        messages.success(request, "Account created successfully. Please login.")
        return redirect("login")
    return render(request, "signup.html")


def loginUser(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("main_page")
        else:
            messages.error(request, "Invalid Credientals")
        return redirect("login")
    return render(request, "login.html")


@login_required(login_url="login")
def logoutUser(request):
    logout(request)
    messages.success(request, "Logged Out.")
    return redirect("login")


@login_required(login_url="login")
def deleteUser(request):
    user = request.user
    logout(request)
    User.delete(user)
    messages.success(request, "Logged Out.")
    return redirect("signup")


@login_required(login_url="login")
def deleteBlog(request, blog_id):
    blog = get_object_or_404(Blog, id=blog_id, user=request.user)
    if blog.user != request.user:
        messages.error(request, "You are not authorized to delete this blog.")
        return redirect("main_page")
    blog.delete()
    messages.success(request, "Blog deleted successfully.")
    return redirect("main_page")


def main_page(request):
    blogs = Blog.objects.all().order_by("-created_at")
    return render(request, "mainPage.html", {"blogs": blogs})


@login_required(login_url="login")
def create_blog(request):
    if request.method == "POST":
        title = request.POST.get("title")
        body = request.POST.get("body")
        Blog.objects.create(title=title, body=body, user=request.user)
        return redirect("profile")
    messages.error(request, "there is a problem while posting the blog.")
    return render(request, "createBlog.html")



def add_comment(request, blog_id):
    blog = get_object_or_404(Blog, id=blog_id)
    if request.method == "POST":
        content = request.POST.get("content")
        if content:
            Comment.objects.create(blog=blog, user=request.user, content=content)
            messages.success(request, "Comment added successfully.")
        else:
            messages.error(request, "Comment cannot be empty.")
    return redirect("main_page")


def profile(request):
    blogs = Blog.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "profile.html", {"blogs": blogs})


def about(request):
    return render(request, "about.html")


def contact(request):
    return render(request, "contact.html")
