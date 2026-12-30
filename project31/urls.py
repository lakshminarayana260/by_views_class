"""
URL configuration for project31 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.urls import path
from app.views import *
from django.views.generic import TemplateView
urlpatterns = [
    path('admin/', admin.site.urls),
    path('FBVstring/',FBVstring,name='FBVstring'),
    path('CBVString/',CBVString.as_view(),name='CBVString'),


    path('FBVHtmlpage/',FBVHtmlpage,name='FBVHtmlpage'),
    path('CBVHtmlpage/',CBVHtmlpage.as_view(),name='CBVHtmlpage'),


    path('insert_school_by_FBV/',insert_school_by_FBV,name='insert_school_by_FBV'),
    path('Insert_school_by_CBV/',Insert_school_by_CBV.as_view(),name='Insert_school_by_CBV'),

    path('direct_from_url/',TemplateView.as_view(template_name='direct_from_url.html'),name='direct_from_url'),

]