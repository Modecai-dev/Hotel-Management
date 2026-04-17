from django import forms
from .models import Payment

class PayementForm(forms.ModelForm):

    class Meta:
        model = Payment
        fields = '__all__'

        labels = {
            'amount_paid': 'Amount Being Paid',
            'payment_type': 'Payment Type',
            'payment_date': 'Payment Date',
            'room_paid_for': 'Room Paid for'
        }

        widgets = {
            'amount_paid': forms.NumberInput(
                attrs = {
                    'class' : 'form-control',
                    'placeholder' : 'Enter amount'
                }
            ),

            'payment_type': forms.Select(
                attrs = {
                    'class': 'form-select'
                }
            ),

            'payment_date': forms.DateInput(
                attrs = {
                    'class': 'form-control',
                    'type': 'date'
                }
            ),

            'room_paid_for': forms.Select(
                attrs = {
                    'class': 'form-select'
                }
            ),
        }

        error_messages = {
            'amount_paid': {
                'required': 'Please enter payment amount.'
            },

            'payment_type': {
                'required': 'Please selext payment type.'
            },

            'payment_date': {
                'required': 'Please choose payment date.'
            },

            'room_paid_for': {
                'required': 'Please select room paid for.'
            },
        }