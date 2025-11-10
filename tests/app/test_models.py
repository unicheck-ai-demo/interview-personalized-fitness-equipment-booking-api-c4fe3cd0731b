from datetime import timedelta

import pytest
from django.contrib.auth import get_user_model
from django.utils import timezone

from app.models import Equipment, EquipmentBooking, NutritionLog, UserProfile, WorkoutPlan

pytestmark = pytest.mark.django_db
User = get_user_model()


def test_user_profile_model():
    user = User.objects.create(username='user1')
    user.set_password('pass')
    user.save()
    profile = UserProfile.objects.create(user=user, role=UserProfile.MEMBER, phone='1234567890')
    assert profile.role == UserProfile.MEMBER
    assert profile.user.username == 'user1'


def test_workout_nutrition_equipment_booking_models():
    user = User.objects.create(username='user2')
    user.set_password('pass')
    user.save()
    trainer = User.objects.create(username='trainer1')
    trainer.set_password('pass')
    trainer.save()
    profile = UserProfile.objects.create(user=user, role=UserProfile.MEMBER)
    trainer_prof = UserProfile.objects.create(user=trainer, role=UserProfile.TRAINER)
    eq = Equipment.objects.create(name='Bench Press')
    plan = WorkoutPlan.objects.create(name='Strength Plan', description='desc', trainer=trainer_prof, member=profile)
    log = NutritionLog.objects.create(
        user_profile=profile, meal='Lunch', calories=700, protein=40, carbs=60, fat=25, linked_workout=plan
    )
    start = timezone.now() + timedelta(hours=1)
    end = start + timedelta(hours=2)
    booking = EquipmentBooking.objects.create(equipment=eq, user_profile=profile, start_time=start, end_time=end)
    assert log.linked_workout == plan
    assert booking.status == 'booked'
    assert booking.equipment == eq
