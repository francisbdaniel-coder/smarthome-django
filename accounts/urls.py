from accounts import views
from django.urls import path


urlpatterns = [
    path('', views.profile_view, name='home'),
    path("profile/", views.profile_view, name="profile"),
    path("edit-profile/", views.edit_profile, name="edit_profile"),
    path("change-password/", views.change_password, name="change_password"),

]