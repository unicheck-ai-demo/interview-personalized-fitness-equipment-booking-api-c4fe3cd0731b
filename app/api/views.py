from rest_framework import status, viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework.views import APIView

from app.api.serializers import (
    EquipmentBookingSerializer,
    EquipmentSerializer,
    NutritionLogSerializer,
    UserProfileSerializer,
    WorkoutPlanSerializer,
)
from app.models import Equipment, EquipmentBooking, NutritionLog, UserProfile, WorkoutPlan
from app.services import (
    EquipmentBookingService,
    EquipmentService,
    NutritionLogService,
    UserProfileService,
    WorkoutPlanService,
)


class HealthCheckView(APIView):
    def get(self, request):
        from django.db import DatabaseError, connection

        try:
            with connection.cursor() as cursor:
                cursor.execute('SELECT PostGIS_Full_Version();')
                cursor.fetchone()
        except DatabaseError as e:
            return Response({'status': 'error', 'db': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        return Response({'status': 'ok'}, status=status.HTTP_200_OK)


class UserProfileViewSet(viewsets.ModelViewSet):
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return UserProfile.objects.select_related('user').all()

    def perform_create(self, serializer):
        # Usually user is attached, but here rely on service
        user = self.request.user
        profile = UserProfileService.create(
            user=user, role=serializer.validated_data.get('role'), phone=serializer.validated_data.get('phone')
        )
        serializer.instance = profile

    def perform_update(self, serializer):
        profile = self.get_object()
        UserProfileService.update(profile, **serializer.validated_data)

    def perform_destroy(self, instance):
        UserProfileService.delete(instance)


class WorkoutPlanViewSet(viewsets.ModelViewSet):
    serializer_class = WorkoutPlanSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return WorkoutPlan.objects.select_related('trainer', 'member').all()

    def perform_create(self, serializer):
        plan = WorkoutPlanService.create(
            name=serializer.validated_data['name'],
            trainer=serializer.validated_data.get('trainer'),
            member=serializer.validated_data.get('member'),
            description=serializer.validated_data['description'],
        )
        serializer.instance = plan

    def perform_update(self, serializer):
        plan = self.get_object()
        WorkoutPlanService.update(plan, **serializer.validated_data)

    def perform_destroy(self, instance):
        WorkoutPlanService.delete(instance)


class NutritionLogViewSet(viewsets.ModelViewSet):
    serializer_class = NutritionLogSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return NutritionLog.objects.select_related('user_profile', 'linked_workout').all()

    def perform_create(self, serializer):
        log = NutritionLogService.create(
            user_profile=serializer.validated_data.get('user_profile'),
            meal=serializer.validated_data['meal'],
            calories=serializer.validated_data['calories'],
            protein=serializer.validated_data['protein'],
            carbs=serializer.validated_data['carbs'],
            fat=serializer.validated_data['fat'],
            linked_workout=serializer.validated_data.get('linked_workout'),
            date=serializer.validated_data.get('date'),
        )
        serializer.instance = log

    def perform_update(self, serializer):
        log = self.get_object()
        NutritionLogService.update(log, **serializer.validated_data)

    def perform_destroy(self, instance):
        NutritionLogService.delete(instance)


class EquipmentViewSet(viewsets.ModelViewSet):
    serializer_class = EquipmentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return Equipment.objects.all()

    def perform_create(self, serializer):
        eq = EquipmentService.create(
            name=serializer.validated_data['name'],
            description=serializer.validated_data.get('description'),
            is_active=serializer.validated_data.get('is_active', True),
            maintenance_due=serializer.validated_data.get('maintenance_due'),
        )
        serializer.instance = eq

    def perform_update(self, serializer):
        eq = self.get_object()
        EquipmentService.update(eq, **serializer.validated_data)

    def perform_destroy(self, instance):
        EquipmentService.delete(instance)


class EquipmentBookingViewSet(viewsets.ModelViewSet):
    serializer_class = EquipmentBookingSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return EquipmentBooking.objects.select_related('equipment', 'user_profile').all()

    def perform_create(self, serializer):
        booking = EquipmentBookingService.create(
            equipment=serializer.validated_data['equipment'],
            user_profile=serializer.validated_data['user_profile'],
            start_time=serializer.validated_data['start_time'],
            end_time=serializer.validated_data['end_time'],
            status=serializer.validated_data.get('status', 'booked'),
        )
        serializer.instance = booking

    def perform_update(self, serializer):
        booking = self.get_object()
        EquipmentBookingService.update(booking, **serializer.validated_data)

    def perform_destroy(self, instance):
        EquipmentBookingService.delete(instance)
