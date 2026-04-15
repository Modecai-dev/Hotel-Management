from django import forms
from .models import Customer


class CustomerForm(forms.ModelForm):

    class Meta:
        model = Customer
        fields = [
            "first_name",
            "last_name",
            "phone_number",
            "email_address",
            "date_registered",
        ]

        labels = {
            "first_name": "First Name",
            "last_name": "Last Name",
            "phone_number": "Phone Number / Contact",
            "email_address": "Email Address",
            "date_registered": "Date Registered",
        }

        widgets = {
            "first_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter first name"
                }
            ),

            "last_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter last name"
                }
            ),

            "phone_number": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. 0700123456"
                }
            ),

            "email_address": forms.EmailInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. user@example.com"
                }
            ),

            "date_registered": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date"
                }
            ),
        }

        from django import forms
from .models import Customer
import re


class CustomerForm(forms.ModelForm):

    class Meta:
        model = Customer
        fields = '__all__'

        error_messages = {
            "first_name": {
                "required": "Please enter the customer's first name.",
            },

            "last_name": {
                "required": "Please enter the customer's last name.",
            },

            "phone_number": {
                "required": "Please provide a phone number.",
            },

            "email_address": {
                "required": "Email address is required.",
                "unique": "This email is already registered.",
            },

            "date_registered": {
                "required": "Please select the registration date.",
            },
        }

        labels = {
            "first_name": "First Name",
            "last_name": "Last Name",
            "phone_number": "Phone Number",
            "email_address": "Email Address",
            "date_registered": "Date Registered",
        }

        widgets = {
            "first_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter first name"
            }),

            "last_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter last name"
            }),

            "phone_number": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "0700123456"
            }),

            "email_address": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "example@email.com"
            }),

            "date_registered": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),
        }


    def clean_first_name(self):
        first_name = self.cleaned_data.get("first_name")

        if len(first_name) < 2:
            raise forms.ValidationError(
                "First name must be at least 2 characters."
            )

        return first_name
    

    def clean_last_name(self):
        last_name = self.cleaned_data.get("last_name")

        if len(last_name) < 2:
            raise forms.ValidationError(
                "Last name must be at least 2 characters."
            )

        return last_name
    

    def clean_phone_number(self):
        phone_number = self.cleaned_data.get("phone_number")

        # Check if the phone number contains only digits
        if not phone_number.isdigit():
            raise forms.ValidationError(
                "Phone number should contain numbers only."
            )


        if len(phone_number) < 10:
            raise forms.ValidationError(
                "Phone number must be at least 10 digits."
            )

        if len(phone_number) > 10:
            raise forms.ValidationError(
                "Phone number cannot exceed 10 digits."
            )

        return phone_number


    def clean_email_address(self):
        email = self.cleaned_data.get("email_address")

        if Customer.objects.filter(email_address=email).exists():
            raise forms.ValidationError(
                "This email is already registered."
            )

        return email
