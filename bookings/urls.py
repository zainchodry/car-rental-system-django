from django.urls import path
from . import views




urlpatterns = [
    path("", views.booking_list, name="booking_list"),
    path("book/<int:car_id>/", views.book_car, name="book_car"),
    path("cancel/<int:booking_id>/", views.cancel_booking, name="cancel_booking"),
]
