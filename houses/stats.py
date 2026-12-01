from django.contrib.auth.models import User

from accounts.models import Booking, Profile
from .models import House, Room


def get_platform_stats():
    """Soma takwimu hai kutoka database (Supabase Postgres kupitia Django ORM)."""
    active_users = User.objects.filter(is_active=True)
    available_houses = House.objects.filter(is_available=True)
    campus_areas = available_houses.values('location').distinct().count()
    if campus_areas == 0:
        campus_areas = len(House.LOCATION_CHOICES)

    total_users = active_users.count()
    total_landlords = Profile.objects.filter(
        user_type=Profile.TYPE_LANDLORD,
        user__is_active=True,
    ).count()

    return {
        'total_users': total_users,
        'total_students': max(total_users - total_landlords, 0),
        'total_landlords': total_landlords,
        'total_houses': available_houses.count(),
        'total_rooms': Room.objects.filter(house__is_available=True).count(),
        'campus_areas': campus_areas,
        'total_bookings': Booking.objects.filter(
            status=Booking.STATUS_APPROVED,
        ).count(),
    }
