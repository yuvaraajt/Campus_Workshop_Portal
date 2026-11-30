from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path("", views.workshop_list, name="workshop_list"),
    path("workshop/<int:pk>/", views.workshop_detail, name="workshop_detail"),
    path("workshop/create/", views.workshop_create, name="workshop_create"),
    path("workshop/<int:pk>/edit/", views.workshop_update, name="workshop_update"),
    path("workshop/<int:pk>/delete/", views.workshop_delete, name="workshop_delete"),
    path("signup/", views.signup, name="signup"),
    path("login/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("profile/", views.profile, name="profile"),
    path("proposals/new/", views.proposal_create, name="proposal_create"),
    path("proposals/mine/", views.my_proposals, name="my_proposals"),
]
