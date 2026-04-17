from django.shortcuts import render, redirect
from rooms.models import Room, RoomType
from rooms.forms import RoomForm, RoomTypeForm

# Create your views here.
def room(request):
    if request.method == 'POST':
        form = RoomForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('rooms_list')
    else:
        form = RoomForm()

    return render(request, 'hotelManagement/rooms2.html', {'form': form})



def roomCategory(request):
    if request.method == 'POST':
        form = RoomTypeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('room_category_list')
    else:
        form = RoomTypeForm()

    return render(request, 'hotelManagement/roomCategory.html', {'form': form})




def roomCategoryList(request):
    room_category = RoomType.objects.all()

    context = {
        'roomCategory': room_category
    }
    return render(request, "hotelManagement/roomCategoryList.html", context)


def roomsList(request):
    all_rooms = Room.objects.all()

    return render(request, "hotelManagement/roomslist.html", {
        'rooms': all_rooms
    })



def roomsEdit(request, room_id):
    room = Room.objects.get(id=room_id)

    if request.method == 'POST':
        form = RoomForm(request.POST, instance=room)

        if form.is_valid():
            form.save()
            return redirect('rooms_list')
    else:
        form = RoomForm(instance=room)

    return render(request, 'hotelManagement/rooms2.html', {'form': form})








def homePage(request):
    total_rooms = Room.objects.count()
    occupied_rooms = Room.objects.filter(room_status='occupied').count()
    available_rooms = Room.objects.filter(room_status='available').count()

    context = {
        'total_rooms': total_rooms,
        'occupied_rooms': occupied_rooms,
        'available_rooms': available_rooms,
        'room': Room.objects.all()
    }

    return render(request, 'hotelManagement/rooms.html', context)




def viewRoom(request, room_id):
    selected_room = Room.objects.get(id=room_id)

    return render(request, 'hotelManagement/viewroom.html', {
        'room': selected_room
    })


def deleteRoom(request, room_id):
    selected_room = Room.objects.get(id=room_id)

    if request.method == 'POST':
        selected_room.delete()
        return redirect('rooms_list')

    return render(request, 'hotelManagement/deleteroom.html', {
        'room': selected_room
    })

