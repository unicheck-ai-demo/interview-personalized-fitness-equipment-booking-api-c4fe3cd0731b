import datetime
import json
from io import StringIO

import pytest
from django.core.management import call_command

from app.models import Equipment, EquipmentBooking, UserProfile

pytestmark = pytest.mark.django_db


@pytest.mark.xfail(strict=True)
def test_equipment_usage_command(user):
    profile = UserProfile.objects.create(user=user, role=UserProfile.MEMBER)
    equipment = Equipment.objects.create(name='Test Machine')
    today = datetime.date.today()
    start1 = datetime.datetime.combine(today, datetime.time(hour=10, minute=30))
    end1 = datetime.datetime.combine(today, datetime.time(hour=12, minute=45))
    EquipmentBooking.objects.create(equipment=equipment, user_profile=profile, start_time=start1, end_time=end1)
    out = StringIO()
    call_command('equipment_usage', equipment.id, today.isoformat(), stdout=out)
    output = out.getvalue().strip()
    data = json.loads(output)
    expected = {str(i): 0 for i in range(24)}
    expected.update({'10': 1, '11': 1, '12': 1})
    assert data == expected
