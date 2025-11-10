from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    EquipmentBookingViewSet,
    EquipmentViewSet,
    HealthCheckView,
    NutritionLogViewSet,
    UserProfileViewSet,
    WorkoutPlanViewSet,
)

router = DefaultRouter()
router.register(r'user-profiles', UserProfileViewSet, basename='userprofile')
router.register(r'workout-plans', WorkoutPlanViewSet, basename='workoutplan')
router.register(r'nutrition-logs', NutritionLogViewSet, basename='nutritionlog')
router.register(r'equipment', EquipmentViewSet, basename='equipment')
router.register(r'equipment-bookings', EquipmentBookingViewSet, basename='equipmentbooking')

urlpatterns = [
    path('', include(router.urls)),
    path('health/', HealthCheckView.as_view(), name='health-check'),
]

app_name = 'api'
