from django.contrib.auth import get_user_model
from django.db import models
from django.utils import timezone

User = get_user_model()


class UserProfile(models.Model):
    MEMBER = 'member'
    TRAINER = 'trainer'
    STAFF = 'staff'
    ROLE_CHOICES = [
        (MEMBER, 'Member'),
        (TRAINER, 'Trainer'),
        (STAFF, 'Staff'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=16, choices=ROLE_CHOICES, db_index=True)
    phone = models.CharField(max_length=20, blank=True)
    joined_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f'{self.user.username} ({self.role})'


class WorkoutPlan(models.Model):
    name = models.CharField(max_length=128)
    description = models.TextField()
    trainer = models.ForeignKey(
        UserProfile,
        null=True,
        blank=True,
        limit_choices_to={'role': UserProfile.TRAINER},
        on_delete=models.SET_NULL,
        related_name='workoutplans_created',
    )
    member = models.ForeignKey(
        UserProfile,
        null=True,
        blank=True,
        limit_choices_to={'role': UserProfile.MEMBER},
        on_delete=models.SET_NULL,
        related_name='assigned_workoutplans',
    )
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class NutritionLog(models.Model):
    user_profile = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='nutrition_logs')
    date = models.DateField(default=timezone.now, db_index=True)
    meal = models.CharField(max_length=128)
    calories = models.IntegerField()
    protein = models.FloatField()
    carbs = models.FloatField()
    fat = models.FloatField()
    linked_workout = models.ForeignKey(
        WorkoutPlan, null=True, blank=True, on_delete=models.SET_NULL, related_name='nutrition_logs'
    )

    def __str__(self):
        return f'{self.user_profile.user.username} {self.date} {self.meal}'


class Equipment(models.Model):
    name = models.CharField(max_length=64)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    maintenance_due = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.name


class EquipmentBooking(models.Model):
    STATUS_CHOICES = [
        ('booked', 'Booked'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    ]
    equipment = models.ForeignKey(Equipment, on_delete=models.CASCADE, related_name='bookings')
    user_profile = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='bookings')
    start_time = models.DateTimeField(db_index=True)
    end_time = models.DateTimeField(db_index=True)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default='booked', db_index=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return (
            f'{self.equipment.name} booked by {self.user_profile.user.username} ({self.start_time} - {self.end_time})'
        )
