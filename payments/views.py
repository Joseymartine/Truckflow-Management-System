from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Sum
from django.utils import timezone
from .models import Payment
from .forms import PaymentForm
from orders.models import Order

def payment_list(request):
    """Display list of all payments with search and filtering"""
    search_query = request.GET.get('search', '')
    status_filter = request.GET.get('status', '')
    payments = Payment.objects.all()
    
    if search_query:
        payments = payments.filter(
            Q(order__customer__name__icontains=search_query) |
            Q(reference_number__icontains=search_query) |
            Q(payment_method__icontains=search_query)
        )
    
    if status_filter:
        payments = payments.filter(status=status_filter)
    
    # Pagination
    paginator = Paginator(payments, 10)  # Show 10 payments per page
    page_number = request.GET.get('page')
    payments = paginator.get_page(page_number)
    
    # Calculate total amounts
    total_confirmed = Payment.objects.filter(status='confirmed').aggregate(Sum('amount'))['amount__sum'] or 0
    total_pending = Payment.objects.filter(status='pending').aggregate(Sum('amount'))['amount__sum'] or 0
    
    context = {
        'payments': payments,
        'search_query': search_query,
        'status_filter': status_filter,
        'total_payments': Payment.objects.count(),
        'total_confirmed': total_confirmed,
        'total_pending': total_pending
    }
    return render(request, 'payments/payment_list.html', context)

def payment_create(request):
    """Create a new payment"""
    order_id = request.GET.get('order')
    initial = {}
    if order_id:
        order = get_object_or_404(Order, id=order_id)
        initial['order'] = order
        initial['amount'] = order.total_price - order.get_payment_status()['total_paid']
    
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.save()
            if payment.status == 'confirmed':
                payment.confirmed_at = timezone.now()
                payment.save()
            messages.success(request, f'Payment of ${payment.amount} recorded successfully!')
            return redirect('payments:payment_detail', pk=payment.pk)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PaymentForm(initial=initial)
    
    context = {'form': form}
    return render(request, 'payments/payment_form.html', context)

def payment_detail(request, pk):
    """Display payment details"""
    payment = get_object_or_404(Payment, pk=pk)
    context = {
        'payment': payment,
        'order': payment.order,
        'payment_status': payment.order.get_payment_status()
    }
    return render(request, 'payments/payment_detail.html', context)

def payment_edit(request, pk):
    """Edit payment information"""
    payment = get_object_or_404(Payment, pk=pk)
    if payment.status == 'confirmed':
        messages.error(request, 'Confirmed payments cannot be edited.')
        return redirect('payments:payment_detail', pk=payment.pk)
    
    if request.method == 'POST':
        form = PaymentForm(request.POST, instance=payment)
        if form.is_valid():
            payment = form.save()
            if payment.status == 'confirmed' and not payment.confirmed_at:
                payment.confirmed_at = timezone.now()
                payment.save()
            messages.success(request, f'Payment updated successfully!')
            return redirect('payments:payment_detail', pk=payment.pk)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PaymentForm(instance=payment)
    
    context = {
        'form': form,
        'payment': payment
    }
    return render(request, 'payments/payment_form.html', context)

def payment_delete(request, pk):
    """Delete a payment"""
    payment = get_object_or_404(Payment, pk=pk)
    if payment.status == 'confirmed':
        messages.error(request, 'Confirmed payments cannot be deleted.')
        return redirect('payments:payment_detail', pk=payment.pk)
    
    if request.method == 'POST':
        payment.delete()
        messages.success(request, 'Payment deleted successfully!')
        return redirect('payments:payment_list')
    
    context = {'payment': payment}
    return render(request, 'payments/payment_delete.html', context)
