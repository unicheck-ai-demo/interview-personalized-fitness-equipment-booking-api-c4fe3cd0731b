from django.db import DatabaseError, connection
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


class HealthCheckView(APIView):
    def get(self, request):
        try:
            with connection.cursor() as cursor:
                cursor.execute('SELECT PostGIS_Full_Version();')
                cursor.fetchone()
        except DatabaseError as e:
            return Response({'status': 'error', 'db': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        return Response({'status': 'ok'}, status=status.HTTP_200_OK)


class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.select_related('user').all()
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class WorkoutPlanViewSet(viewsets.ModelViewSet):
    queryset = WorkoutPlan.objects.select_related('trainer', 'member').all()
    serializer_class = WorkoutPlanSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class NutritionLogViewSet(viewsets.ModelViewSet):
    queryset = NutritionLog.objects.select_related('user_profile', 'linked_workout').all()
    serializer_class = NutritionLogSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class EquipmentViewSet(viewsets.ModelViewSet):
    queryset = Equipment.objects.all()
    serializer_class = EquipmentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class EquipmentBookingViewSet(viewsets.ModelViewSet):
    queryset = EquipmentBooking.objects.select_related('equipment', 'user_profile').all()
    serializer_class = EquipmentBookingSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
