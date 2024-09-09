"""
URL configuration for the registration project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

# Importing necessary Django modules and views
from django.contrib import admin  # This allows the use of Django's admin interface.
from django.urls import path  # The path function maps URLs to views.
from app1 import views  # Import your views from the 'app1' app (this is the app containing your logic).
from django.conf import settings  # To access settings like MEDIA_URL and MEDIA_ROOT.
from django.conf.urls.static import static  # Allows serving static files (like media files) in development mode.

# Import the custom view to handle media uploads and sending emails
from app1.views import upload_and_send_email_view  # This imports the view responsible for handling the file upload and email-sending functionality.

# Defining URL patterns for routing
urlpatterns = [
    path('admin/', admin.site.urls),  # Route for accessing the Django admin interface.
    
    # User registration, login, and homepage routing
    path('', views.SignupPage, name='signup'),  # Routes the root URL to the 'SignupPage' view. The root URL ('') loads the signup page.
    path('login/', views.LoginPage, name='login'),  # Route to the login page.
    path('home/', views.HomePage, name='home'),  # Route to the homepage after login.
    path('logout/', views.LogoutPage, name='logout'),  # Route to log the user out.
    
    # Media upload routes
    path('upload/', views.upload_view, name='upload_view'),  # Route for uploading media files (handled by `upload_view`).
    path('upload-and-send-email/', upload_and_send_email_view, name='upload_and_send_email'),  # Route to upload media and send an email (handled by `upload_and_send_email_view`).
]

# Serve media files during development
if settings.DEBUG:  # This condition checks if the project is in debug mode (development).
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)  # If in debug mode, serve media files from MEDIA_URL using MEDIA_ROOT.

