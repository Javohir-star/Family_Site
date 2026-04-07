from django.urls import path

from apps.users.views.person import (
    PersonCreateAPIView,
    PersonListAPIView,
    PersonRetrieveAPIView,
    PersonUpdateAPIView,
    PersonDestroyAPIView,
)

urlpatterns = [
    path("people/", PersonListAPIView.as_view(), name="person-list"),
    path(
        "people/<int:pk>/",
        PersonRetrieveAPIView.as_view(),
        name="person-detail",
    ),
    path("people/create/", PersonCreateAPIView.as_view(), name="person-create"),
    path("people/update/<int:pk>/", PersonUpdateAPIView.as_view(), name="person-update"),
    path("people/delete/<int:pk>/", PersonDestroyAPIView.as_view(), name="person-delete"),
]