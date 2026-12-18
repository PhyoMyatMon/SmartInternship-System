
from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.user_login, name="login"),
    path("register/", views.register, name="register"),
    path("logout/", views.user_logout, name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("lecturer/", views.lecturer_dashboard, name="lecturer_dashboard"),
    path("profile/", views.profile, name="profile"),
    path("internship-requests/", views.internship_requests, name="internship_requests"),
    path("internship-requests/new/", views.create_request, name="create_request"),
    path("internship-requests/<int:request_id>/<str:decision>/", views.review_request, name="review_request"),

    # Lab 06 API URLs
    path(
        "api/v1/internships/",
        views.InternshipRequestListCreateView.as_view(),
        name="internship-list-create"
    ),
    path(
        "api/v1/internships/<int:pk>/",
        views.InternshipRequestDetailView.as_view(),
        name="internship-detail"
    ),
]
