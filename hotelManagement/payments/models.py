from django.db import models
from rooms.models import Room

# Create your models here.
class Payment(models.Model):
    PAYMENT = [
        ('Mobile Money', 'Mobile Money'),
        ('Cash', 'Cash'),
        ]
    
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2)
    payment_type = models.CharField(max_length=20, choices=PAYMENT)
    payment_date = models.DateField()
    room_paid_for = models.ForeignKey(
        Room,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f'{self.room_paid_for} - {self.amount_paid}'
