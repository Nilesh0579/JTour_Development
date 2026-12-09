
from django.contrib import admin
from .models import ContactMessage, Destination, Booking

admin.site.register(ContactMessage)
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'destination',
        'booking_date',
        'visitors',
        'status',
        'created_at'
    )

    list_filter = ('status', 'booking_date')
    search_fields = ('user__username', 'destination__name')

@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'category', 'entry_fee', 'created_at')
    list_filter = ('category', 'location')
    search_fields = ('name', 'location')
