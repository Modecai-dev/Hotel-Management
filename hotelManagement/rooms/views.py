from django.shortcuts import render, redirect
from rooms.models import Room, RoomType
from rooms.forms import RoomForm, RoomTypeForm

# Create your views here.
def room(request):
    if request.method == 'POST':
        form = RoomForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = RoomForm()
    return render(request, 'hotelManagement/rooms2.html', {'form': form})


def roomCategory(request):
    if request.method == 'POST':
        form = RoomTypeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/')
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

    context = {
        'rooms': all_rooms
    }
    return render(request, "hotelManagement/roomslist.html", context)


def roomsEdit(request, room_id):
    rooms = Room.objects.get(room_id)
    if request.method == 'POST':
        form = RoomForm(request.POST, instance=rooms)

        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = RoomForm(instance=rooms)
    return render(request, 'hotelManagement/rooms2.html', {'form': form})







def homePage(request):
    total_rooms = 0
    occupied_rooms = 0
    all_rooms = Room.objects.all()
    for each in all_rooms:
        total_rooms = total_rooms + 1
        if each.room_status == 'Occupied':
            occupied_rooms = occupied_rooms + 1
    
    available_rooms = total_rooms - occupied_rooms

    context = {
        'total_rooms' : total_rooms,
        'occupied_rooms' : occupied_rooms,
        'available_rooms': available_rooms,
        'room' : all_rooms
    }
    return render(request, 'hotelManagement/rooms.html', context)


def addRoom(request):
    if request.method == 'POST':
        body = request.POST
        s_roomnumber = body.get('room_number')
        s_category = body.get('category')
        s_status = body.get('status')

        room = Room(
            room_number = s_roomnumber,
            room_category = s_category,
            room_status = s_status
        )
        room.save()
        return redirect('/')

    return render(request, 'hotelManagement/addrooms.html')


def viewRoom(request, room_id):
    selected_room = Room.objects.get(id=room_id)

    context = {
        'room': selected_room
    }

    return render(request, 'hotelManagement/viewroom.html', context)


def editRoom(request, room_id):
    selected_room = Room.objects.get(id=room_id)

    if request.method == 'POST':
        body = request.POST

        selected_room.room_number = body.get('room_number')
        selected_room.room_category = body.get('category')
        selected_room.room_status = body.get('status')

        selected_room.save()
        return redirect('/')

    context = {
        'room': selected_room
    }

    return render(request, 'hotelManagement/editroom.html', context)


def deleteRoom(request, room_id):
    selected_room = Room.objects.get(id=room_id)
    if request.method == 'POST':
        selected_room.delete()
        return redirect('/')
    
    context = {
        'room' : selected_room
    }

    return render(request, 'hotelManagement/deleteroom.html', context)
