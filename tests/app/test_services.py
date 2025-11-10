import pytest
from django.contrib.auth import get_user_model

from app.models import Equipment, UserProfile
from app.services import EquipmentService, UserProfileService

pytestmark = pytest.mark.django_db
User = get_user_model()


def test_user_profile_crud():
    user = User.objects.create(username='service_user')
    user.set_password('pass')
    user.save()
    profile = UserProfileService.create(user=user, role=UserProfile.MEMBER)
    assert UserProfile.objects.count() == 1
    fetched = UserProfileService.get(profile.pk)
    assert fetched.user == user
    profile = UserProfileService.update(profile, phone='9999')
    assert profile.phone == '9999'
    UserProfileService.delete(profile)
    assert UserProfile.objects.count() == 0


def test_equipment_crud():
    eq = EquipmentService.create(name='Squat Rack', description='Heavy duty rack')
    assert Equipment.objects.count() == 1
    eq2 = EquipmentService.get(eq.pk)
    assert eq2.name == 'Squat Rack'
    eq = EquipmentService.update(eq, is_active=False)
    assert eq.is_active is False
    EquipmentService.delete(eq)
    assert Equipment.objects.count() == 0
