import pytest
from django.urls import reverse

from app.models import Equipment

pytestmark = pytest.mark.django_db


def test_create_and_get_equipment(api_client):
    eq = Equipment.objects.create(name='Barbell', description='Olympic bar')
    url = reverse('api:equipment-detail', args=[eq.pk])
    resp = api_client.get(url)
    assert resp.status_code == 200
    assert resp.data['name'] == 'Barbell'
