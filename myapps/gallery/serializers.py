from rest_framework import serializers
from .models import Category, Photo, Comment

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug"]

class PhotoSerializer(serializers.ModelSerializer):
    owner_username = serializers.ReadOnlyField(source="owner.username")
    categories = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all(), many=True)

    class Meta:
        model = Photo
        fields = [
            "id", "title", "description", "image", "owner", "owner_username",
            "categories", "status", "likes_count", "created_at"
        ]
        read_only_fields = ["owner", "status", "likes_count", "created_at"]

    def create(self, validated_data):
        cats = validated_data.pop("categories", [])
        photo = Photo.objects.create(**validated_data)
        if cats:
            photo.categories.set(cats)
        return photo

class CommentSerializer(serializers.ModelSerializer):
    author_username = serializers.ReadOnlyField(source="author.username")

    class Meta:
        model = Comment
        fields = ["id", "photo", "author", "author_username", "content", "created_at"]
        read_only_fields = ["author", "created_at"]
