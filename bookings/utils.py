from .models import Booking




def is_car_available(car, start_date, end_date):
    overlapping_bookings = Booking.objects.filter(
        car=car,
        status__in=["pending", "confirmed"],
        start_date__lte=end_date,
        end_date__gte=start_date
    )
    return not overlapping_bookings.exists()
