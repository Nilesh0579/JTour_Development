
from django.contrib import admin
from .models import ContactMessage, Destination, Booking, DestinationImage

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    search_fields = ('name', 'email', 'subject')
    list_filter = ('created_at',)
    ordering = ('-created_at',)
    list_per_page = 10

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
    ordering = ('-created_at',)
    list_per_page = 10
class DestinationImageInline(admin.TabularInline):
    model = DestinationImage
    extra = 3
@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'category', 'entry_fee', 'created_at')
    list_filter = ('category', 'location')
    search_fields = ('name', 'location')
    ordering = ('name',)
    list_per_page = 10
    inlines =[DestinationImageInline]