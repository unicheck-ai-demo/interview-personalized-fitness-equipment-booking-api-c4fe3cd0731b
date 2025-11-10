from datetime import timedelta

import pytest
from django.contrib.auth import get_user_model
from django.utils import timezone

from app.models import Equipment, NutritionLog, UserProfile, WorkoutPlan
from app.services import EquipmentBookingService

pytestmark = pytest.mark.django_db
User = get_user_model()


def test_complete_booking_and_progress():
    user = User.objects.create(username='progressuser')
    user.set_password('pass')
    user.save()
    profile = UserProfile.objects.create(user=user, role=UserProfile.MEMBER)
    eq = Equipment.objects.create(name='Row Machine')
    plan = WorkoutPlan.objects.create(name='Row Starter', description='desc', trainer=None, member=profile)
    now = timezone.now()
    booking = EquipmentBookingService.create(eq, profile, now, now + timedelta(hours=1))
    NutritionLog.objects.create(
        user_profile=profile,
        date=now.date(),
        meal='pre',
        calories=1800,
        protein=100,
        carbs=140,
        fat=33,
        linked_workout=plan,
    )
    completed_booking = EquipmentBookingService.complete_booking_and_update_progress(booking.pk)
    assert completed_booking.status == 'completed'
    plan.refresh_from_db()
    assert 'Increase caloric intake' in plan.description or 'Maintain current plan.' in plan.description
