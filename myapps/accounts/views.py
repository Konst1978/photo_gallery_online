from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from myapps.gallery.models import Photo
from django.core.paginator import Paginator
from .forms import SignupForm
from .models import Profile

def signup(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password"],
                email=form.cleaned_data["email"],
            )

            Profile.objects.filter(user=user).update(
                full_name=form.cleaned_data["full_name"],
                city=form.cleaned_data["city"],
                country=form.cleaned_data["country"],
                nickname=form.cleaned_data["nickname"],
            )

            user = authenticate(username=form.cleaned_data["username"], password=form.cleaned_data["password"])
            if user:
                login(request, user)
            return redirect("index")
    else:
        form = SignupForm()
    return render(request, "accounts/signup.html", {"form": form})

@login_required
def profile(request):
    page = int(request.GET.get("page", "1") or 1)
    page_size = int(request.GET.get("page_size", "12") or 12)
    qs = Photo.objects.filter(owner=request.user).order_by("-created_at")
    paginator = Paginator(qs, page_size)
    page_obj = paginator.get_page(page)
    return render(request, "accounts/profile.html", {
        "page_obj": page_obj,
        "photos": page_obj.object_list,
    })
