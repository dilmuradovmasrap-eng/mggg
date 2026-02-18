from rest_framework import serializers
from .models import Branch, Manager, Course, Group, Student, Teacher

# -----------------------------
# Сериализатор филиалов
# -----------------------------
class BranchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Branch
        fields = '__all__'  # включаем все поля модели

# -----------------------------
# Сериализатор менеджеров
# -----------------------------
class ManagerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Manager
        fields = '__all__'

# -----------------------------
# Сериализатор курсов
# -----------------------------
class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'
        # Либо перечислять явно:
        # fields = ['id', 'title', 'duration_months', 'description', 'level', 'price', 'max_students', 'manager']

# -----------------------------
# Сериализатор групп
# -----------------------------
class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = '__all__'
        # Или явно:
        # fields = ['id', 'name', 'schedule', 'max_students', 'course']

# -----------------------------
# Сериализатор студентов
# -----------------------------
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'
        # Или явно:
        # fields = ['id', 'name', 'age', 'email', 'phone', 'address', 'group']

# -----------------------------
# Сериализатор преподавателей
# -----------------------------
class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'
        # Или явно:
        # fields = ['id', 'name', 'phone', 'course', 'experience_years', 'group']
