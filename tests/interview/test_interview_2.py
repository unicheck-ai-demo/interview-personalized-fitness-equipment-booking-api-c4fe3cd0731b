import pytest
from django.utils import timezone

from app.services import EquipmentService

pytestmark = pytest.mark.django_db


@pytest.mark.xfail(strict=True)
def test_equipment_available_hours_fractional():
    # Given an equipment booking of 3 hours and 15 minutes on a specific date
    today = timezone.now().date()
    equipment_id = 1  # assume an existing equipment
    # Simulate booking calculations: get available hours
    available = EquipmentService.get_available_hours(equipment_id, today)
    # Expect 24 hours in a day minus 3.25 hours booked
    assert available == pytest.approx(24 - 3.25, rel=1e-3)
