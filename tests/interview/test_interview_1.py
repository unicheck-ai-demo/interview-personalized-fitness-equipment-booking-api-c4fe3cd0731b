import pytest
from django.urls import reverse
from django.utils import timezone
from rest_framework import status

from app.models import UserProfile

pytestmark = pytest.mark.django_db


@pytest.mark.xfail(strict=True)
def test_nutrition_log_excessive_calories(user, authenticated_api_client):
    profile = UserProfile.objects.create(user=user, role=UserProfile.MEMBER)
    today = timezone.now().date().isoformat()
    url = reverse('api:nutritionlog-list')
    payload = {
        'user_profile_id': profile.id,
        'date': today,
        'meal': 'Big Feast',
        'calories': 15000,
        'protein': 100.0,
        'carbs': 200.0,
        'fat': 50.0,
    }
    response = authenticated_api_client.post(url, payload, format='json')
    assert response.status_code == status.HTTP_400_BAD_REQUEST
