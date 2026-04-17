from django.urls import path
from .views import (
    room,
    roomCategory,
    roomCategoryList,
    roomsList,
    roomsEdit,
    viewRoom,
    deleteRoom
)

urlpatterns = [

    # 🔹 Rooms
    path('add/', room, name='add_room'),
    path('list/', roomsList, name='rooms_list'),
    path('edit/<int:room_id>/', roomsEdit, name='editRoom'),
    path('view/<int:room_id>/', viewRoom, name='viewRoom'),
    path('delete/<int:room_id>/', deleteRoom, name='deleteRoom'),

    # 🔹 Room Categories
    path('category/add/', roomCategory, name='add_category'),
    path('category/list/', roomCategoryList, name='room_category_list'),

]
