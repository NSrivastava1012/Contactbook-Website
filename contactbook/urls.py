from django.contrib import admin
from django.urls import path, include
from contacts import views as contacts_views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Main contacts app (with namespace)
    path('', include(('contacts.urls', 'contacts'), namespace='contacts')),

    # Built-in Django auth URLs: login, logout, password reset, etc.
    path('accounts/', include('django.contrib.auth.urls')),

    # Signup page (function-based view from contacts/views.py)
    path('signup/', contacts_views.signup, name='signup'),
]
