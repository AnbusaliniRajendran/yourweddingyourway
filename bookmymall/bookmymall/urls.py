"""
URL configuration for bookmymall project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.contrib import admin
from django.urls import path, include
from venues import views as venue_views
from django.contrib.auth import views as auth_views
from users import views as user_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # homepage + search
    path('', venue_views.home, name='home'),
    path('search/', venue_views.search, name='search'),

    # extra pages
    path('venues/', venue_views.venues_page, name='venues'),
    path('services/', venue_views.services, name='services'),
    path('contact/', venue_views.contact, name='contact'),

    # authentication
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', user_views.register, name='register'),

    # Gmail login (django-allauth)
    path('accounts/', include('allauth.urls')),
    path('venues/<int:venue_id>/book/', venue_views.book_venue, name='book_venue'),
    path('services/<int:service_id>/book/', venue_views.book_service, name='book_service'),


]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
