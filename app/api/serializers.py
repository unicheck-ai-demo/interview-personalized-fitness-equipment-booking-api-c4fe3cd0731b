from django.contrib.auth import get_user_model
from rest_framework import serializers

from app.models import Equipment, EquipmentBooking, NutritionLog, UserProfile, WorkoutPlan

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email')


class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    role = serializers.ChoiceField(choices=UserProfile.ROLE_CHOICES)

    class Meta:
        model = UserProfile
        fields = ('id', 'user', 'role', 'phone', 'joined_at')


class WorkoutPlanSerializer(serializers.ModelSerializer):
    trainer = UserProfileSerializer(read_only=True)
    member = UserProfileSerializer(read_only=True)

    class Meta:
        model = WorkoutPlan
        fields = ('id', 'name', 'description', 'trainer', 'member', 'created_at', 'updated_at')


class NutritionLogSerializer(serializers.ModelSerializer):
    user_profile = UserProfileSerializer(read_only=True)
    linked_workout = WorkoutPlanSerializer(read_only=True)

    class Meta:
        model = NutritionLog
        fields = ('id', 'user_profile', 'date', 'meal', 'calories', 'protein', 'carbs', 'fat', 'linked_workout')


class EquipmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Equipment
        fields = ('id', 'name', 'description', 'is_active', 'maintenance_due')


class EquipmentBookingSerializer(serializers.ModelSerializer):
    equipment = EquipmentSerializer(read_only=True)
    user_profile = UserProfileSerializer(read_only=True)
    status = serializers.ChoiceField(choices=EquipmentBooking.STATUS_CHOICES)

    class Meta:
        model = EquipmentBooking
        fields = ('id', 'equipment', 'user_profile', 'start_time', 'end_time', 'status', 'created_at', 'updated_at')
