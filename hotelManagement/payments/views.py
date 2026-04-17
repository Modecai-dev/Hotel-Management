from django.shortcuts import render, redirect
from .models import Payment
from .forms import PayementForm

# Create your views here.
def payment_list(request):
    payments = Payment.objects.all()

    context = {
        'payments': payments
    }

    return render(request, 'payments/payment_list.html', context)


def add_payment(request):
    form = PayementForm(request.POST)

    if form.is_valid():
        form.save()
        return redirect('payment_list')
    else:
        form = PayementForm()
    
    return render(request, 'payments/payment_form.html', {'form': form})
