# 🚗 Car Rental System (Django)

A complete **Car Rental Management System** built with Django.\
This project is designed for rental businesses to manage cars,
customers, bookings, payments, and reports.

------------------------------------------------------------------------

## 📌 Features

### 1. Accounts App

-   User registration and login
-   Role-based access: **Admin**, **Staff**, **Customer**
-   Profile management

### 2. Cars App

-   Add, edit, delete cars (Admin/Staff)
-   Upload car images
-   Set availability and price per day
-   Customers can view available cars

### 3. Bookings App

-   Customers can book cars
-   Date & time availability checking
-   Cancel or update bookings
-   Admin can manage all bookings

### 4. Payments App

-   Handle payments for bookings
-   Store transaction details
-   Payment status (Pending, Completed, Failed)
-   (Optional) Integrate with Stripe / PayPal

### 5. Reports App

-   Admin dashboard with summary stats
-   Total cars, bookings, payments, revenue
-   Recent bookings & payments
-   Export to Excel/PDF (optional)

------------------------------------------------------------------------

## 🛠️ Tech Stack

-   **Backend:** Django (Python)
-   **Frontend:** HTML, Bootstrap
-   **Database:** SQLite (default), can switch to PostgreSQL/MySQL
-   **Authentication:** Django built-in auth
-   **Payment Integration:** Stripe/PayPal (future scope)

------------------------------------------------------------------------

## 🚀 Installation

1.  **Clone the repository**

    ``` bash
    git clone https://github.com/yourusername/car-rental-system-django.git
    cd car-rental-system-django
    ```

2.  **Create and activate virtual environment**

    ``` bash
    python -m venv venv
    source venv/bin/activate   # On Linux/Mac
    venv\Scripts\activate    # On Windows
    ```

3.  **Install dependencies**

    ``` bash
    pip install -r requirements.txt
    ```

4.  **Run migrations**

    ``` bash
    python manage.py makemigrations
    python manage.py migrate
    ```

5.  **Create superuser**

    ``` bash
    python manage.py createsuperuser
    ```

6.  **Run server**

    ``` bash
    python manage.py runserver
    ```

7.  Open in browser:\
    👉 http://127.0.0.1:8000/

------------------------------------------------------------------------

## 📂 Project Structure

    car_rental_system/
    │── accounts/      # User authentication & profiles
    │── cars/          # Car listings
    │── bookings/      # Car bookings
    │── payments/      # Payment handling
    │── reports/       # Admin reports & dashboard
    │── templates/     # Shared HTML templates (base.html, etc.)
    │── manage.py
    │── README.md
    │── requirements.txt

------------------------------------------------------------------------

## 📸 Screenshots (Optional)

-   Login Page\
-   Car List Page\
-   Booking Form\
-   Payment Success Page\
-   Admin Dashboard

------------------------------------------------------------------------

## 🤝 Contributing

1.  Fork the repo\
2.  Create a new branch (`feature-new`)\
3.  Commit changes\
4.  Push to branch\
5.  Create Pull Request

------------------------------------------------------------------------

## 📜 License

This project is licensed under the **MIT License**.

------------------------------------------------------------------------

## 👨‍💻 Author

Developed by **Zain Choudry (enigmatix)** 🚀