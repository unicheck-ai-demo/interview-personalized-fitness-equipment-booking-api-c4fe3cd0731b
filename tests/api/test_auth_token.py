import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.authtoken.models import Token

pytestmark = pytest.mark.django_db
User = get_user_model()


def test_token_authentication(api_client):
    user = User.objects.create(username='tokenuser')
    user.set_password('123pass')
    user.save()
    Token.objects.create(user=user)
    url = reverse('api:auth-token')
    resp = api_client.post(url, {'username': 'tokenuser', 'password': '123pass'})
    assert resp.status_code == 200
    assert 'token' in resp.data
