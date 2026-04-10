from django.contrib import admin
from .models import Venue, VenueImage,  Service, ServiceBooking, ContactMessage

class VenueImageInline(admin.TabularInline):
    model = VenueImage
    extra = 1  # how many empty slots to show

@admin.register(Venue)
class VenueAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'locality', 'venue_type', 'capacity', 'price_range', 'created_by')
    inlines = [VenueImageInline]

@admin.register(VenueImage)
class VenueImageAdmin(admin.ModelAdmin):
    list_display = ('venue', 'image')

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'price_range')
    search_fields = ('name',)

@admin.register(ServiceBooking)
class ServiceBookingAdmin(admin.ModelAdmin):
    list_display = ('service', 'user', 'date', 'created_at')
    list_filter = ('service', 'date')

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at')
    search_fields = ('name', 'email')