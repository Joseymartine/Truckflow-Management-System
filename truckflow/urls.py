"""
URL configuration for truckflow project.
"""
from django.urls import path, include
from django.views.generic import RedirectView
from .admin_site import admin_site

urlpatterns = [
    path('admin/', admin_site.urls),
    path('accounts/', include('accounts.urls')),
    path('customers/', include('customers.urls')),
    path('orders/', include('orders.urls', namespace='orders')),
    path('drivers/', include('drivers.urls', namespace='drivers')),
    path('lorries/', include('lorries.urls', namespace='lorries')),
    path('payments/', include('payments.urls', namespace='payments')),
    path('', RedirectView.as_view(url='/customers/'), name='home'),
]