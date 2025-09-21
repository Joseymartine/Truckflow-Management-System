from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Order
from .forms import OrderForm
from customers.models import Customer
from lorries.models import Lorry
from drivers.models import Driver

def order_list(request):
    """Display list of all orders with search functionality"""
    search_query = request.GET.get('search', '')
    orders = Order.objects.all()
    
    if search_query:
        orders = orders.filter(
            Q(customer__name__icontains=search_query) |
            Q(material_type__icontains=search_query) |
            Q(status__icontains=search_query)
        )
    
    # Pagination
    paginator = Paginator(orders, 10)  # Show 10 orders per page
    page_number = request.GET.get('page')
    orders = paginator.get_page(page_number)
    
    context = {
        'orders': orders,
        'search_query': search_query,
        'total_orders': Order.objects.count()
    }
    return render(request, 'orders/order_list.html', context)

def order_create(request):
    """Create a new order"""
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save()
            messages.success(request, f'Order #{order.id} created successfully!')
            return redirect('orders:order_detail', pk=order.pk)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = OrderForm()
    
    context = {
        'form': form,
        'customers': Customer.objects.filter(is_active=True),
        'lorries': Lorry.objects.filter(is_active=True, status='available'),
        'drivers': Driver.objects.filter(is_active=True, status='available')
    }
    return render(request, 'orders/order_form.html', context)

def order_detail(request, pk):
    """Display order details"""
    order = get_object_or_404(Order, pk=pk)
    context = {
        'order': order,
        'payments': order.payments.all()
    }
    return render(request, 'orders/order_detail.html', context)

def order_edit(request, pk):
    """Edit an existing order"""
    order = get_object_or_404(Order, pk=pk)
    
    if request.method == 'POST':
        form = OrderForm(request.POST, instance=order)
        if form.is_valid():
            order = form.save()
            messages.success(request, f'Order #{order.id} updated successfully!')
            return redirect('orders:order_detail', pk=order.pk)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = OrderForm(instance=order)
    
    context = {
        'form': form,
        'order': order,
        'customers': Customer.objects.filter(is_active=True),
        'lorries': Lorry.objects.filter(is_active=True),
        'drivers': Driver.objects.filter(is_active=True)
    }
    return render(request, 'orders/order_form.html', context)

def order_delete(request, pk):
    """Delete an order"""
    order = get_object_or_404(Order, pk=pk)
    
    if request.method == 'POST':
        order_id = order.id
        order.delete()
        messages.success(request, f'Order #{order_id} deleted successfully!')
        return redirect('orders:order_list')
    
    context = {'order': order}
    return render(request, 'orders/order_delete.html', context)
