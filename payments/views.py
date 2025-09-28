from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from bookings.models import Booking
from .models import Payment
from .forms import PaymentForm

@login_required
def payment_list(request):
    if request.user.role in ["admin", "staff"]:
        payments = Payment.objects.all()
    else:
        payments = Payment.objects.filter(booking__customer=request.user)
    return render(request, "payment_list.html", {"payments": payments})


@login_required
def make_payment(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, customer=request.user)

    if hasattr(booking, "payment"):
        messages.warning(request, "Payment already made for this booking.")
        return redirect("payment_list")

    if request.method == "POST":
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.booking = booking
            payment.amount = booking.total_price
            payment.status = "completed"   # simulate success
            payment.transaction_id = f"TXN{booking.id}123"
            payment.save()
            messages.success(request, "Payment successful!")
            return redirect("payment_list")
    else:
        form = PaymentForm(initial={"amount": booking.total_price})

    return render(request, "make_payment.html", {"form": form, "booking": booking})
