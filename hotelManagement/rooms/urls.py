from django.urls import path
from .views import homePage, addRoom, viewRoom, editRoom, deleteRoom, room, roomCategory, roomCategoryList, roomsList, roomsEdit

urlpatterns = [
    path('', room, name='room'),
    path('roomCategory', roomCategory),
    path('roomCategoryList', roomCategoryList),
    path('roomsList', roomsList, name='rooms_list'),
    path('roomsEdit/<int:room_id>/', roomsEdit, name='editRoom'),

    # path('', homePage, name='homePage'),
    # path('add', addRoom, name='addRoom'),
    path('view/<int:room_id>/', viewRoom, name='viewRoom'),
    # path('edit/<int:room_id>/', editRoom, name='editRoom'),
    # path('delete/<int:room_id>/', deleteRoom, name='deleteRoom')
]
