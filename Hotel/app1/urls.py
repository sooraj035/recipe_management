"""
URL configuration for hotel project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from app1 import views
from django.conf.urls.static import static
from django.conf import settings
app_name = 'app1'

urlpatterns = [
    path('login/', views.Login.as_view(),name='login'),
    path('logout/', views.Logout.as_view(),name='logout'),
    path('', views.Home.as_view(),name='home'),
    path('register', views.Register.as_view(),name='register'),
    path('addrecipe', views.AddRecipe.as_view(),name='addrecipe'),
    path('viewrecipe', views.ViewRecipe.as_view(),name='viewrecipe'),
    path('recipedetails/<int:id>', views.RecipeDetails.as_view(),name='recipedetails'),
    path('adminhome/', views.AdminHome.as_view(),name='adminhome'),
    path('customerhome/', views.CustomerHome.as_view(),name='customerhome'),
    path('addreview/<int:i>', views.AddReview.as_view(),name='addreview'),
    path('deletereview/', views.DeleteReview.as_view(),name='deletereview'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
