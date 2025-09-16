from django.urls import path
from . import views

urlpatterns = [
    path("", views.ContactListView.as_view(), name="contact_list"),
    path("contact/add/", views.ContactCreateView.as_view(), name="contact_add"),
    path("contact/<int:pk>/", views.ContactDetailView.as_view(), name="contact_detail"),
    path("contact/<int:pk>/edit/", views.ContactUpdateView.as_view(), name="contact_edit"),
    path("contact/<int:pk>/delete/", views.ContactDeleteView.as_view(), name="contact_delete"),
    # Remove or comment out signup until a view is ready
    # path("signup/", views.signup, name="signup"),
]
