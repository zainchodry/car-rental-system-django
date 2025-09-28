from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Car
from .forms import CarForm



@login_required
def car_list(request):
    cars = Car.objects.filter(available=True)
    return render(request, "car_list.html", {"cars": cars})

@login_required
def car_detail(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    return render(request, "car_detail.html", {"car": car})


@login_required
def add_car(request):
    # if request.user.role not in ["admin", "staff"]:
    #     return redirect("car_list")
    if request.method == "POST":
        form = CarForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("car_list")
    else:
        form = CarForm()
    return render(request, "add_car.html", {"form": form})

@login_required
def edit_car(request, car_id):
    if request.user.role not in ["admin", "staff"]:
        return redirect("car_list")
    car = get_object_or_404(Car, id=car_id)
    if request.method == "POST":
        form = CarForm(request.POST, request.FILES, instance=car)
        if form.is_valid():
            form.save()
            return redirect("car_detail", car_id=car.id)
    else:
        form = CarForm(instance=car)
    return render(request, "add_car.html", {"form": form})

@login_required
def delete_car(request, car_id):
    if request.user.role not in ["admin", "staff"]:
        return redirect("car_list")
    car = get_object_or_404(Car, id=car_id)
    car.delete()
    return redirect("car_list")
