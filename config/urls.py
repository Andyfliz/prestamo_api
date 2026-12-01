
from django.contrib import admin
from django.urls import path, include

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)


urlpatterns = [

    # Panel administrativo
    path("admin/", admin.site.urls),

    # API SmartConnect
    path("api/", include("inventory.urls")),

    # Login JWT
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),

    # Renovación del token
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),

]
