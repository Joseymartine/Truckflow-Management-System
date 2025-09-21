from django.contrib import admin
from django.contrib.admin import AdminSite
from django.utils.translation import gettext_lazy as _

class TruckflowAdminSite(AdminSite):
    # Text to put at the end of each page's <title>.
    site_title = _('Sand & Stone Transport Admin')

    # Text to put in each page's <h1> (and above login form).
    site_header = _('Sand & Stone Transport Management')

    # Text to put at the top of the admin index page.
    index_title = _('Transport Management Administration')

    # URL for the "View site" link at the top of each admin page.
    site_url = '/'

admin_site = TruckflowAdminSite(name='truckflow_admin')
