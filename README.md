# Emergency Service Provider

A location-based automated dispatch system that connects users with the nearest emergency services (Ambulance, Fire, Police) using GPS data.

## 🚑 Features
- **Geolocation tracking**: Automatically detects user location.
- **Service Dispatch**: Finds the nearest available unit based on distance (Haversine formula).
- **Real-time Status**: Dispatch status updates (Pending, En Route, Arrived).
- **Admin Panel**: For managing fleet and emergency requests.

## 🛠️ Tech Stack
- **Language**: Python 3.9+
- **Framework**: Django 4.0
- **Database**: MySQL / SQLite
- **API**: Google Maps API (Distance Matrix)

## 📦 Requirements
```text
Django>=4.0
djangorestframework>=3.14
mysqlclient>=2.1
geopy>=2.3
requests>=2.28
```

## 🚀 Getting Started
1. Clone the repository.
2. Configure `settings.py` with your MySQL credentials.
3. Run migrations: `python manage.py migrate`.
4. Start server: `python manage.py runserver`.
