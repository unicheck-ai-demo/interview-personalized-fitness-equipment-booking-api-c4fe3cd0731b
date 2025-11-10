# Personalized Fitness & Equipment Booking API

## Overview
A robust Django backend for fitness centers that provides personalized workout and nutrition plans, real-time equipment booking, and progress analytics for members, trainers, and staff.

## Architecture & Stack
- **Frameworks:** Django 4, Django REST Framework
- **Database:** PostgreSQL + PostGIS
- **Async/Notifications:** Celery, Redis
- **Design Patterns:** Layered Architecture, Service Layer, Repository Pattern, Resource-Based API

## Data Model
### UserProfile
- Links to Django User
- Roles: member, trainer, staff
- Personal details

### WorkoutPlan
- Created by trainers
- Assigned to members
- Linked with NutritionLogs for analytic tracking

### NutritionLog
- Logs member meals & macros (calories, protein, carbs, fat)
- Linked to WorkoutPlan

### Equipment
- Core resource for gym facilities
- Tracks status, maintenance, and booking

### EquipmentBooking
- Booking records for equipment rentals
- Ensures conflict-free booking via row-level locking
- Has status (booked, completed, cancelled)

## Features
- **User & Role Management:** Role-based auth (DRF token)
- **Workout Plan CRUD:** Assign & update via trainers
- **Nutrition Tracking:** Validations for macros/calories
- **Equipment Booking:** Real-time slot reservation, double-booking protection
- **Progress Reports:** Aggregated analytics using workout, nutrition, booking data
- **Notifications:** Async reminders (Celery stub)

## Business Logic
- **Booking Concurrency:** Row-level locks and checks prevent overlapping reservations
- **Multi-step Progress Update:** Transactional updates for progress, analytics, plan modifications
- **Service Layer:** All business logic is outside views/controllers
- **Strict Validation:** Serializers validate input ranges and logic
- **Indexing:** Date/times/roles indexed for query performance

## How To Test
- Endpoints: `/api/`
- Auth: `/api/auth/token/` ([TokenAuthentication](https://www.django-rest-framework.org/api-guide/authentication/#tokenauthentication))
- Run: `make setup && make test` in terminal

## Extending & Integrating
- Notifications can integrate any email or push provider via Celery
- Progress analytics can be extended using Django ORM/SQL for joins

## Contact
info@unicheck.ai
