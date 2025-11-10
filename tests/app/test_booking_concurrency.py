from datetime import timedelta

import pytest
from django.contrib.auth import get_user_model
from django.db import DatabaseError
from django.utils import timezone

from app.models import Equipment, UserProfile
from app.services import EquipmentBookingService

pytestmark = pytest.mark.django_db

User = get_user_model()


def test_conflict_free_booking():
    user = User.objects.create(username='bookuser')
    user.set_password('pass')
    user.save()
    profile = UserProfile.objects.create(user=user, role=UserProfile.MEMBER)
    equipment = Equipment.objects.create(name='Treadmill')
    now = timezone.now()
    booking1 = EquipmentBookingService.create(equipment, profile, now, now + timedelta(hours=1))
    assert booking1.pk is not None
    with pytest.raises(DatabaseError):
        EquipmentBookingService.create(equipment, profile, now, now + timedelta(hours=1))
