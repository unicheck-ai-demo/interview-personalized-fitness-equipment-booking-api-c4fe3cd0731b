
from celery import shared_task
from django.contrib.auth import get_user_model
from django.db import DatabaseError, transaction

from app.models import Equipment, EquipmentBooking, NutritionLog, UserProfile, WorkoutPlan

User = get_user_model()


class UserProfileService:
    @staticmethod
    def create(user, role, phone=None):
        return UserProfile.objects.create(user=user, role=role, phone=phone or '')

    @staticmethod
    def get(pk):
        return UserProfile.objects.select_related('user').get(pk=pk)

    @staticmethod
    def update(profile, **kwargs):
        for k, v in kwargs.items():
            setattr(profile, k, v)
        profile.save()
        return profile

    @staticmethod
    def delete(profile):
        profile.delete()


class WorkoutPlanService:
    @staticmethod
    def create(name, trainer, member, description):
        return WorkoutPlan.objects.create(name=name, trainer=trainer, member=member, description=description)

    @staticmethod
    def get(pk):
        return WorkoutPlan.objects.select_related('trainer', 'member').get(pk=pk)

    @staticmethod
    def update(plan, **kwargs):
        for k, v in kwargs.items():
            setattr(plan, k, v)
        plan.save()
        return plan

    @staticmethod
    def delete(plan):
        plan.delete()


class NutritionLogService:
    @staticmethod
    def create(user_profile, meal, calories, protein, carbs, fat, linked_workout=None, date=None):
        return NutritionLog.objects.create(
            user_profile=user_profile,
            meal=meal,
            calories=calories,
            protein=protein,
            carbs=carbs,
            fat=fat,
            linked_workout=linked_workout,
            date=date or None,
        )

    @staticmethod
    def get(pk):
        return NutritionLog.objects.select_related('user_profile', 'linked_workout').get(pk=pk)

    @staticmethod
    def update(log, **kwargs):
        for k, v in kwargs.items():
            setattr(log, k, v)
        log.save()
        return log

    @staticmethod
    def delete(log):
        log.delete()


class EquipmentService:
    @staticmethod
    def create(name, description=None, is_active=True, maintenance_due=None):
        return Equipment.objects.create(
            name=name, description=description or '', is_active=is_active, maintenance_due=maintenance_due
        )

    @staticmethod
    def get(pk):
        return Equipment.objects.get(pk=pk)

    @staticmethod
    def update(equipment, **kwargs):
        for k, v in kwargs.items():
            setattr(equipment, k, v)
        equipment.save()
        return equipment

    @staticmethod
    def delete(equipment):
        equipment.delete()


class EquipmentBookingService:
    @staticmethod
    @transaction.atomic
    def create(equipment, user_profile, start_time, end_time, status='booked'):
        # Row-level lock to avoid double booking (conflict-free)
        from django.db import connection

        with connection.cursor() as cursor:
            cursor.execute('SELECT id FROM app_equipment WHERE id = %s FOR UPDATE', [equipment.id])
        # check for overlaps
        conflict = (
            EquipmentBooking.objects.filter(
                equipment=equipment, status='booked', start_time__lt=end_time, end_time__gt=start_time
            )
            .select_for_update()
            .exists()
        )
        if conflict:
            raise DatabaseError('Equipment already booked in requested slot.')
        return EquipmentBooking.objects.create(
            equipment=equipment, user_profile=user_profile, start_time=start_time, end_time=end_time, status=status
        )

    @staticmethod
    def get(pk):
        return EquipmentBooking.objects.select_related('equipment', 'user_profile').get(pk=pk)

    @staticmethod
    def update(booking, **kwargs):
        for k, v in kwargs.items():
            setattr(booking, k, v)
        booking.save()
        return booking

    @staticmethod
    def delete(booking):
        booking.delete()

    @staticmethod
    @transaction.atomic
    def complete_booking_and_update_progress(booking_id):
        booking = EquipmentBooking.objects.select_for_update().get(pk=booking_id)
        booking.status = 'completed'
        booking.save()
        try:
            user_profile = booking.user_profile
            # update all related nutrition logs for the booking day
            logs = NutritionLog.objects.select_for_update().filter(
                user_profile=user_profile, date=booking.start_time.date()
            )
            # sample analytics: sum calories, update next workout
            total_calories = sum(log.calories for log in logs)
            workout_plans = WorkoutPlan.objects.filter(member=user_profile).order_by('-created_at')
            if workout_plans.exists():
                latest_plan = workout_plans.first()
                if total_calories < 2000:
                    latest_plan.description += '\nIncrease caloric intake next week.'
                else:
                    latest_plan.description += '\nMaintain current plan.'
                latest_plan.save()
            # analytics log stub (extend in real usage)
        except Exception as exc:
            transaction.set_rollback(True)
            raise exc
        return booking


@shared_task(name='send_booking_reminder_email')
def send_booking_reminder_email(booking_id):
    # Imagine integration with email API here
    return f'Reminder for booking {booking_id} sent.'
