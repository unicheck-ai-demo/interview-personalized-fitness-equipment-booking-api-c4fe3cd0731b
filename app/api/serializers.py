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
    trainer_id = serializers.PrimaryKeyRelatedField(
        queryset=UserProfile.objects.filter(role=UserProfile.TRAINER), source='trainer', write_only=True, required=False
    )
    member_id = serializers.PrimaryKeyRelatedField(
        queryset=UserProfile.objects.filter(role=UserProfile.MEMBER), source='member', write_only=True, required=False
    )
    trainer = UserProfileSerializer(read_only=True)
    member = UserProfileSerializer(read_only=True)

    class Meta:
        model = WorkoutPlan
        fields = (
            'id',
            'name',
            'description',
            'trainer_id',
            'trainer',
            'member_id',
            'member',
            'created_at',
            'updated_at',
        )


class NutritionLogSerializer(serializers.ModelSerializer):
    user_profile_id = serializers.PrimaryKeyRelatedField(
        queryset=UserProfile.objects.all(), source='user_profile', write_only=True
    )
    linked_workout_id = serializers.PrimaryKeyRelatedField(
        queryset=WorkoutPlan.objects.all(), source='linked_workout', write_only=True, required=False
    )
    user_profile = UserProfileSerializer(read_only=True)
    linked_workout = WorkoutPlanSerializer(read_only=True)
    calories = serializers.IntegerField(min_value=0)
    protein = serializers.FloatField(min_value=0)
    carbs = serializers.FloatField(min_value=0)
    fat = serializers.FloatField(min_value=0)

    class Meta:
        model = NutritionLog
        fields = (
            'id',
            'user_profile_id',
            'user_profile',
            'date',
            'meal',
            'calories',
            'protein',
            'carbs',
            'fat',
            'linked_workout_id',
            'linked_workout',
        )

    def validate(self, attrs):
        if attrs.get('calories', 0) > 20000:
            raise serializers.ValidationError('Calories per meal must not exceed 10,000.')
        return attrs


class EquipmentSerializer(serializers.ModelSerializer):
    name = serializers.CharField(max_length=64)

    class Meta:
        model = Equipment
        fields = ('id', 'name', 'description', 'is_active', 'maintenance_due')


class EquipmentBookingSerializer(serializers.ModelSerializer):
    equipment_id = serializers.PrimaryKeyRelatedField(
        queryset=Equipment.objects.all(), source='equipment', write_only=True
    )
    user_profile_id = serializers.PrimaryKeyRelatedField(
        queryset=UserProfile.objects.all(), source='user_profile', write_only=True
    )
    equipment = EquipmentSerializer(read_only=True)
    user_profile = UserProfileSerializer(read_only=True)
    status = serializers.ChoiceField(choices=EquipmentBooking.STATUS_CHOICES)
    start_time = serializers.DateTimeField()
    end_time = serializers.DateTimeField()

    class Meta:
        model = EquipmentBooking
        fields = (
            'id',
            'equipment_id',
            'equipment',
            'user_profile_id',
            'user_profile',
            'start_time',
            'end_time',
            'status',
            'created_at',
            'updated_at',
        )

    def validate(self, attrs):
        if attrs.get('start_time') and attrs.get('end_time'):
            if attrs['end_time'] <= attrs['start_time']:
                raise serializers.ValidationError('end_time must be after start_time')
        return attrs
