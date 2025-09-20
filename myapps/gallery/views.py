from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.db.models import Count
from django.core.paginator import Paginator
from .models import Photo, Category, Like, Comment
from .forms import UploadForm

def index(request):
    cat = request.GET.get("category")
    sort = request.GET.get("sort", "date")
    page = int(request.GET.get("page", "1") or 1)
    page_size = int(request.GET.get("page_size", "12") or 12)

    qs = Photo.objects.filter(status="APPROVED").select_related("owner").prefetch_related("categories")
    if cat:
        qs = qs.filter(categories__id=cat)
    qs = qs.order_by("-likes_count", "-created_at") if sort == "popular" else qs.order_by("-created_at")

    paginator = Paginator(qs, page_size)
    page_obj = paginator.get_page(page)

    return render(request, "gallery/index.html", {
        "page_obj": page_obj,
        "photos": page_obj.object_list,
        "categories": Category.objects.order_by("name"),
        "current_cat": cat,
        "sort": sort,
        "page_size": page_size,
    })

def detail(request, pk):
    p = get_object_or_404(Photo.objects.select_related("owner"), pk=pk)
    if request.method == "POST" and request.user.is_authenticated:
        if "like" in request.POST:
            Like.objects.get_or_create(photo=p, user=request.user)
        elif "unlike" in request.POST:
            Like.objects.filter(photo=p, user=request.user).delete()
        elif "comment" in request.POST and request.POST.get("content"):
            Comment.objects.create(photo=p, author=request.user, content=request.POST["content"])
        # синхронизировать счётчик
        p.likes_count = p.likes.count()
        p.save(update_fields=["likes_count"])
        return redirect("photo_detail", pk=pk)
    return render(request, "gallery/detail.html", {"p": p})

@login_required
def upload(request):
    if request.method == "POST":
        form = UploadForm(request.POST, request.FILES)
        if form.is_valid():
            photo = form.save(commit=False)
            photo.owner = request.user
            photo.status = "PENDING"  # на модерацию
            photo.save()
            form.save_m2m()
            return redirect("index")
    else:
        form = UploadForm()
    return render(request, "gallery/upload.html", {"form": form})

@login_required
def delete_my_photo(request, pk):
    p = get_object_or_404(Photo, pk=pk, owner=request.user)
    if request.method == "POST":
        p.delete()
        return redirect("account_profile")
    return render(request, "gallery/confirm_delete.html", {"p": p})
