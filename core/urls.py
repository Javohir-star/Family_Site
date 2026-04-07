from django.conf import settings
from django.contrib import admin
from django.urls import include, path
from apps.users.view import home
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
# from rest_framework_simplejwt.views import (
#     TokenObtainPairView,
#     TokenRefreshView,
# )

urlpatterns = [
    path("", include("apps.users.urls")),
    path("users/", include("apps.users.urls")),
    path("admin/", admin.site.urls),
    # path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    # path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "swagger/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    path('admin/', admin.site.urls),
    path('', home),
    # path("i18n/", include("django.conf./urls.i18n"), name="set_language"),
]
