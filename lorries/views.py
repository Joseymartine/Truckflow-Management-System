from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Lorry
from .forms import LorryForm

def lorry_list(request):
    """Display list of all lorries with search functionality"""
    search_query = request.GET.get('search', '')
    lorries = Lorry.objects.filter(is_active=True)
    
    if search_query:
        lorries = lorries.filter(
            Q(plate_number__icontains=search_query) |
            Q(status__icontains=search_query)
        )
    
    # Pagination
    paginator = Paginator(lorries, 10)  # Show 10 lorries per page
    page_number = request.GET.get('page')
    lorries = paginator.get_page(page_number)
    
    context = {
        'lorries': lorries,
        'search_query': search_query,
        'total_lorries': Lorry.objects.filter(is_active=True).count()
    }
    return render(request, 'lorries/lorry_list.html', context)

def lorry_create(request):
    """Register a new lorry"""
    if request.method == 'POST':
        form = LorryForm(request.POST)
        if form.is_valid():
            lorry = form.save()
            messages.success(request, f'Lorry "{lorry.plate_number}" registered successfully!')
            return redirect('lorries:lorry_detail', pk=lorry.pk)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = LorryForm()
    
    context = {'form': form}
    return render(request, 'lorries/lorry_form.html', context)

def lorry_detail(request, pk):
    """Display lorry details and assignment history"""
    lorry = get_object_or_404(Lorry, pk=pk, is_active=True)
    context = {
        'lorry': lorry,
        'current_driver': lorry.get_current_driver(),
        'recent_orders': lorry.orders.all()[:5]  # Latest 5 orders
    }
    return render(request, 'lorries/lorry_detail.html', context)

def lorry_edit(request, pk):
    """Edit lorry information"""
    lorry = get_object_or_404(Lorry, pk=pk, is_active=True)
    
    if request.method == 'POST':
        form = LorryForm(request.POST, instance=lorry)
        if form.is_valid():
            form.save()
            messages.success(request, f'Lorry "{lorry.plate_number}" updated successfully!')
            return redirect('lorries:lorry_detail', pk=lorry.pk)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = LorryForm(instance=lorry)
    
    context = {
        'form': form,
        'lorry': lorry
    }
    return render(request, 'lorries/lorry_form.html', context)

def lorry_delete(request, pk):
    """Soft delete a lorry (set is_active to False)"""
    lorry = get_object_or_404(Lorry, pk=pk, is_active=True)
    
    if request.method == 'POST':
        # Check if lorry has any active drivers
        if lorry.drivers.filter(is_active=True).exists():
            messages.error(request, 'Cannot delete lorry with assigned drivers.')
            return redirect('lorries:lorry_detail', pk=lorry.pk)
        
        lorry.is_active = False
        lorry.status = 'inactive'
        lorry.save()
        messages.success(request, f'Lorry "{lorry.plate_number}" deleted successfully!')
        return redirect('lorries:lorry_list')
    
    context = {'lorry': lorry}
    return render(request, 'lorries/lorry_delete.html', context)
