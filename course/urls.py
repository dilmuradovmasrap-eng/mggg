from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ManagerViewSet, CourseViewSet, TeacherViewSet, GroupViewSet, StudentViewSet

router = DefaultRouter()
router.register('managers', ManagerViewSet)
router.register('courses', CourseViewSet)
router.register('teachers', TeacherViewSet)
router.register('groups', GroupViewSet)
router.register('students', StudentViewSet)

urlpatterns = [
    path('', include(router.urls)),
]