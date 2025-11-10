from datetime import timedelta

import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.utils import timezone
from rest_framework import status

from app.models import Equipment, UserProfile

pytestmark = pytest.mark.django_db
User = get_user_model()


def test_create_equipment_booking(authenticated_api_client):
    user = User.objects.create(username='equip_member')
    user.set_password('pass')
    user.save()
    profile = UserProfile.objects.create(user=user, role=UserProfile.MEMBER)
    equipment = Equipment.objects.create(name='Bike')
    url = reverse('api:equipmentbooking-list')
    start_time = timezone.now()
    end_time = start_time + timedelta(hours=1)
    payload = {
        'equipment_id': equipment.id,
        'user_profile_id': profile.id,
        'start_time': start_time.isoformat(),
        'end_time': end_time.isoformat(),
        'status': 'booked',
    }
    response = authenticated_api_client.post(url, payload, format='json')
    assert response.status_code == status.HTTP_201_CREATED
    data = response.data
    assert data['equipment']['id'] == equipment.id
    assert data['user_profile']['id'] == profile.id
    assert data['status'] == 'booked'
