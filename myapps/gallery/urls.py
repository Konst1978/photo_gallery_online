from django.urls import path
from .views import index, detail, upload, delete_my_photo

urlpatterns = [
    path("", index, name="index"),
    path("photo/<int:pk>/", detail, name="photo_detail"),
    path("upload/", upload, name="upload"),
    path("photo/<int:pk>/delete/", delete_my_photo, name="delete_my_photo"),
]
