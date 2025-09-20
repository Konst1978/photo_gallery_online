from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static
from myapps.gallery.admin_views import stats_page
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path("admin/gallery/stats/", stats_page, name="admin_gallery_stats"),
    path("admin/", admin.site.urls),


    path("", include("myapps.gallery.urls")),

    path("account/", include("django.contrib.auth.urls")),
    path("account/", include("myapps.accounts.urls")),
    path("api/gallery/", include("myapps.gallery.api")),
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
