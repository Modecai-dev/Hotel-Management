"""
URL configuration for hotelManagement project.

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
from rooms.views import homePage, addRoom, viewRoom, editRoom, deleteRoom, room, roomCategory, roomCategoryList, roomsList, roomsEdit

urlpatterns = [
    path('admin/', admin.site.urls),
    path('room', room),
    path('roomCategory', roomCategory),
    path('roomCategoryList', roomCategoryList),
    path('roomsList', roomsList),
    path('roomsEdit/<int:room_id>/', roomsEdit, name='editRoom'),

    path('', homePage, name='homePage'),
    path('add', addRoom, name='addRoom'),
    path('view/<int:room_id>/', viewRoom, name='viewRoom'),
    path('edit/<int:room_id>/', editRoom, name='editRoom'),
    path('delete/<int:room_id>/', deleteRoom, name='deleteRoom')
]
