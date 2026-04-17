from django import forms
from rooms.models import Room, RoomType

class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = '__all__'

        widgets = {
            'room_number': forms.TextInput(attrs={'class': 'form-control'}),
            'room_category': forms.Select(attrs={'class': 'form-select'}),
            'room_status': forms.Select(attrs={'class': 'form-select'}),
        }

        error_messages = {
            'room_number': {'required': 'Please enter the room number'},
            'room_category': {'required': 'Please select the room category'},
        }


class RoomTypeForm(forms.ModelForm):
    class Meta:
        model = RoomType
        fields = ['name', 'price']

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
        }
