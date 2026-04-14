from django import forms
from rooms.models import Room, RoomType

class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = '__all__'
        error_messages = {
            'room_number': {'required': 'please enter the room number'},
            'room_category': {'required': 'please enter the room category'},
        }


class RoomTypeForm(forms.ModelForm):
    class Meta:
        model = RoomType
        fields = ['name', 'price']