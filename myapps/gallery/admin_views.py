from datetime import timedelta
from django.utils import timezone
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render
from django.db.models import Count
from .models import Photo, Category, Comment, Like

@staff_member_required
def stats_page(request):
    now = timezone.now()
    since = now - timedelta(days=30)

    status_counts = (
        Photo.objects.values("status")
        .annotate(cnt=Count("id"))
        .order_by("-cnt")
    )

    by_date = (
        Photo.objects.filter(created_at__gte=since)
        .extra(select={"day": "date(created_at)"})
        .values("day")
        .annotate(cnt=Count("id"))
        .order_by("day")
    )

    top_cats = (
        Category.objects.annotate(pcnt=Count("photos"))
        .order_by("-pcnt")[:10]
    )

    top_authors = (
        Photo.objects.values("owner__username")
        .annotate(pcnt=Count("id"))
        .order_by("-pcnt")[:10]
    )

    comments_30d = Comment.objects.filter(created_at__gte=since).count()
    likes_30d = Like.objects.filter(photo__created_at__gte=since).count()

    return render(request, "admin/gallery_stats.html", {
        "status_counts": status_counts,
        "by_date": by_date,
        "top_cats": top_cats,
        "top_authors": top_authors,
        "comments_30d": comments_30d,
        "likes_30d": likes_30d,
        "since": since.date(),
        "now": now.date(),
    })
