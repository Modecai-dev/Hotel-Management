from django.shortcuts import render, redirect
from .models import Customer
from .forms import CustomerForm

# Create your views here.
def customer_list(request):
    customers = Customer.objects.all()
    return render(request, 'customer/customer_list.html', {'customers': customers})


def add_customer(request):
    form = CustomerForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('customer_list')

    return render(request, 'customer/customer_form.html', {'form': form})


def edit_customer(request, customer_id):
    customer = Customer.objects.get(id=customer_id)

    form = CustomerForm(request.POST or None, instance=customer)

    if form.is_valid():
        form.save()
        return redirect('customer_list')

    return render(request, 'customer/customer_form.html', {'form': form})
