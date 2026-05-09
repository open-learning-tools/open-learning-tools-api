from __future__ import annotations

from django.urls import path

from . import views

urlpatterns = [
    path("auth-status/", views.auth_status, name="olt-auth-status"),
    path("healthz/", views.healthz, name="olt-healthz"),
]
