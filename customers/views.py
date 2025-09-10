from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Customer
from .forms import CustomerRegistrationForm

def customer_list(request):
    """Display list of all customers with search functionality"""
    search_query = request.GET.get('search', '')
    customers = Customer.objects.filter(is_active=True)
    
    if search_query:
        customers = customers.filter(
            Q(name__icontains=search_query) |
            Q(phone__icontains=search_query) |
            Q(address__icontains=search_query)
        )
    
    # Pagination
    paginator = Paginator(customers, 10)  # Show 10 customers per page
    page_number = request.GET.get('page')
    customers = paginator.get_page(page_number)
    
    context = {
        'customers': customers,
        'search_query': search_query,
        'total_customers': Customer.objects.filter(is_active=True).count()
    }
    return render(request, 'customers/customer_list.html', context)

def customer_register(request):
    """Register a new customer"""
    if request.method == 'POST':
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            customer = form.save()
            messages.success(request, f'Customer "{customer.name}" registered successfully!')
            return redirect('customer_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CustomerRegistrationForm()
    
    context = {'form': form}
    return render(request, 'customers/customer_register.html', context)

def customer_detail(request, pk):
    """Display customer details and order history"""
    customer = get_object_or_404(Customer, pk=pk, is_active=True)
    
    # Get customer's orders (you'll implement this later)
    # orders = customer.orders.all()[:5]  # Latest 5 orders
    
    context = {
        'customer': customer,
        # 'recent_orders': orders,
    }
    return render(request, 'customers/customer_detail.html', context)

def customer_edit(request, pk):
    """Edit customer information"""
    customer = get_object_or_404(Customer, pk=pk, is_active=True)
    
    if request.method == 'POST':
        form = CustomerRegistrationForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            messages.success(request, f'Customer "{customer.name}" updated successfully!')
            return redirect('customer_detail', pk=customer.pk)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CustomerRegistrationForm(instance=customer)
    
    context = {
        'form': form,
        'customer': customer
    }
    return render(request, 'customers/customer_edit.html', context)

def customer_delete(request, pk):
    """Soft delete a customer (set is_active to False)"""
    customer = get_object_or_404(Customer, pk=pk, is_active=True)
    
    if request.method == 'POST':
        customer.is_active = False
        customer.save()
        messages.success(request, f'Customer "{customer.name}" deleted successfully!')
        return redirect('customer_list')
    
    context = {'customer': customer}
    return render(request, 'customers/customer_delete.html', context)