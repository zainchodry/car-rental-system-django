from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import BookingForm
from .models import Booking
from .utils import is_car_available
from cars.models import Car


@login_required
def booking_list(request):
    if request.user.role in ["admin", "staff"]:
        bookings = Booking.objects.all()
    else:
        bookings = request.user.bookings.all()
    return render(request, "booking_list.html", {"bookings": bookings})


@login_required
def book_car(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.customer = request.user
            booking.car = car
            if is_car_available(car, booking.start_date, booking.end_date):
                booking.status = "confirmed"
                booking.save()
                messages.success(request, "Car booked successfully!")
                return redirect("booking_list")
            else:
                messages.error(request, "Car is not available for these dates.")
    else:
        form = BookingForm(initial={"car": car})
    return render(request, "book_car.html", {"form": form, "car": car})


@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, customer=request.user)
    if booking.status in ["pending", "confirmed"]:
        booking.status = "cancelled"
        booking.save()
        messages.success(request, "Booking cancelled successfully!")
    return redirect("booking_list")
