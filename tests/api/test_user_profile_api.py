import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse

from app.models import UserProfile

pytestmark = pytest.mark.django_db
User = get_user_model()


def test_create_and_get_user_profile(api_client):
    user = User.objects.create(username='apiuser')
    user.set_password('testpass')
    user.save()
    profile = UserProfile.objects.create(user=user, role=UserProfile.MEMBER)
    url = reverse('api:userprofile-detail', args=[profile.pk])
    resp = api_client.get(url)
    assert resp.status_code == 200
    assert resp.data['role'] == UserProfile.MEMBER
    assert resp.data['user']['username'] == 'apiuser'
