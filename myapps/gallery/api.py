from rest_framework import viewsets, permissions, routers, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q
from .models import Category, Photo, Comment, Like
from .serializers import CategorySerializer, PhotoSerializer, CommentSerializer

class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True

        if hasattr(obj, "owner"):
            return obj.owner == request.user
        if hasattr(obj, "author"):
            return obj.author == request.user
        return False

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all().order_by("name")
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter]
    search_fields = ["name", "slug"]

class PhotoViewSet(viewsets.ModelViewSet):
    ordering = ["-created_at"]
    queryset = Photo.objects.all().select_related("owner").prefetch_related("categories")
    serializer_class = PhotoSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["title", "description", "owner__username"]
    ordering_fields = ["created_at", "likes_count"]

    def get_queryset(self):
        qs = super().get_queryset()
        user = self.request.user

        if not (user and user.is_staff):
            if user.is_authenticated:
                qs = qs.filter(Q(status="APPROVED") | Q(owner=user))
            else:
                qs = qs.filter(status="APPROVED")

        cat = self.request.query_params.get("category")
        if cat:
            qs = qs.filter(categories__id=cat)

        return qs

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user, status="PENDING")

    def perform_destroy(self, instance):
        user = self.request.user

        if instance.owner == user or user.is_staff or user.is_superuser:
            return super().perform_destroy(instance)
        from rest_framework.exceptions import PermissionDenied
        raise PermissionDenied("Удаление разрешено только владельцу или администратору")

    @action(detail=True, methods=["post"], permission_classes=[permissions.IsAuthenticated])
    def like(self, request, pk=None):
        p = self.get_object()
        Like.objects.get_or_create(photo=p, user=request.user)
        p.likes_count = p.likes.count()
        p.save(update_fields=["likes_count"])
        return Response({"likes_count": p.likes_count})

    @action(detail=True, methods=["post"], permission_classes=[permissions.IsAuthenticated])
    def unlike(self, request, pk=None):
        p = self.get_object()
        Like.objects.filter(photo=p, user=request.user).delete()
        p.likes_count = p.likes.count()
        p.save(update_fields=["likes_count"])
        return Response({"likes_count": p.likes_count})

    @action(detail=True, methods=["post"], permission_classes=[permissions.IsAdminUser])
    def approve(self, request, pk=None):
        p = self.get_object()
        p.status = "APPROVED"
        p.save(update_fields=["status"])
        return Response({"status": p.status})

    @action(detail=True, methods=["post"], permission_classes=[permissions.IsAdminUser])
    def reject(self, request, pk=None):
        p = self.get_object()
        p.status = "REJECTED"
        p.save(update_fields=["status"])
        return Response({"status": p.status})

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all().select_related("author", "photo")
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["content", "author__username"]
    ordering_fields = ["created_at"]

    def get_queryset(self):
        qs = super().get_queryset()
        photo_id = self.request.query_params.get("photo")
        if photo_id:
            qs = qs.filter(photo_id=photo_id)
        return qs

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

router = routers.DefaultRouter()
router.register(r"categories", CategoryViewSet, basename="category")
router.register(r"photos", PhotoViewSet, basename="photo")
router.register(r"comments", CommentViewSet, basename="comment")

urlpatterns = router.urls
