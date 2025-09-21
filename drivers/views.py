from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Driver
from .forms import DriverForm

def driver_list(request):
    """Display list of all drivers with search functionality"""
    search_query = request.GET.get('search', '')
    drivers = Driver.objects.filter(is_active=True)
    
    if search_query:
        drivers = drivers.filter(
            Q(name__icontains=search_query) |
            Q(license_number__icontains=search_query) |
            Q(phone__icontains=search_query)
        )
    
    # Pagination
    paginator = Paginator(drivers, 10)  # Show 10 drivers per page
    page_number = request.GET.get('page')
    drivers = paginator.get_page(page_number)
    
    context = {
        'drivers': drivers,
        'search_query': search_query,
        'total_drivers': Driver.objects.filter(is_active=True).count()
    }
    return render(request, 'drivers/driver_list.html', context)

def driver_create(request):
    """Register a new driver"""
    if request.method == 'POST':
        form = DriverForm(request.POST)
        if form.is_valid():
            driver = form.save()
            messages.success(request, f'Driver "{driver.name}" registered successfully!')
            return redirect('drivers:driver_detail', pk=driver.pk)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = DriverForm()
    
    context = {'form': form}
    return render(request, 'drivers/driver_form.html', context)

def driver_detail(request, pk):
    """Display driver details and assignment history"""
    driver = get_object_or_404(Driver, pk=pk, is_active=True)
    context = {
        'driver': driver,
        'recent_orders': driver.orders.all()[:5]  # Latest 5 orders
    }
    return render(request, 'drivers/driver_detail.html', context)

def driver_edit(request, pk):
    """Edit driver information"""
    driver = get_object_or_404(Driver, pk=pk, is_active=True)
    
    if request.method == 'POST':
        form = DriverForm(request.POST, instance=driver)
        if form.is_valid():
            form.save()
            messages.success(request, f'Driver "{driver.name}" updated successfully!')
            return redirect('drivers:driver_detail', pk=driver.pk)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = DriverForm(instance=driver)
    
    context = {
        'form': form,
        'driver': driver
    }
    return render(request, 'drivers/driver_form.html', context)

def driver_delete(request, pk):
    """Soft delete a driver (set is_active to False)"""
    driver = get_object_or_404(Driver, pk=pk, is_active=True)
    
    if request.method == 'POST':
        driver.is_active = False
        driver.status = 'inactive'
        driver.save()
        messages.success(request, f'Driver "{driver.name}" deleted successfully!')
        return redirect('drivers:driver_list')
    
    context = {'driver': driver}
    return render(request, 'drivers/driver_delete.html', context)
