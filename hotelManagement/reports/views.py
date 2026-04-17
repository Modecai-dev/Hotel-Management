from django.shortcuts import render
from rooms.models import Room
from guests.models import Customer
from payments.models import Payment

# Create your views here.
def reports_dashboard(request):
    total_rooms = Room.objects.count()
    total_customers = Customer.objects.count()
    total_payments = Payment.objects.count()

    payments = Payment.objects.all()
    total_revenue = 0

    for payment in payments:
        total_revenue = total_revenue + payment.amount_paid

    context = {
        'total_rooms': total_rooms,
        'total_customers': total_customers,
        'total_payments': total_payments,
        'total_revenue': total_revenue
    }

    return render(request, 'reports/dashboard.html', context)