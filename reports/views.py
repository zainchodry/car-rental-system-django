from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from bookings.models import Booking
from payments.models import Payment
from cars.models import Car
from django.db.models import Sum
from django.contrib.auth.decorators import login_required


@login_required
def dashboard(request):
    total_cars = Car.objects.count()
    total_bookings = Booking.objects.count()
    total_payments = Payment.objects.filter(status="completed").count()
    total_revenue = (
        Payment.objects.filter(status="completed").aggregate(total_amount=Sum("amount"))["total_amount"] or 0
    )


    recent_bookings = Booking.objects.order_by("-created_at")[:5]


    recent_payments = Payment.objects.filter(status="completed").order_by("-payment_date")[:5]

    context = {
        "total_cars": total_cars,
        "total_bookings": total_bookings,
        "total_payments": total_payments,
        "total_revenue": total_revenue,
        "recent_bookings": recent_bookings,
        "recent_payments": recent_payments,
    }
    return render(request, "dashboard.html", context)



