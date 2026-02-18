from django.db import models

# -----------------------------
# Филиалы
# -----------------------------
class Branch(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=100, default='')
    address = models.TextField(blank=True)
    phone = models.CharField(max_length=20, default='')
    email = models.EmailField(default='')
    is_active = models.BooleanField(default=True)
    opened_date = models.DateField(null=True, blank=True)

    def str(self):
        return self.name


# -----------------------------
# Менеджеры
# -----------------------------
class Manager(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(default='')
    position = models.CharField(max_length=100, default='')
    phone = models.CharField(max_length=20, default='')

    def str(self):
        return self.name


# -----------------------------
# Курсы
# -----------------------------
class Course(models.Model):
    title = models.CharField(max_length=100)
    duration_months = models.IntegerField(default=6)  # значение по умолчанию
    description = models.TextField(blank=True)
    level = models.CharField(max_length=50, default='Beginner')
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    max_students = models.IntegerField(default=10)
    manager = models.ForeignKey(Manager, on_delete=models.SET_NULL, null=True, blank=True)

    def str(self):
        return self.title


# -----------------------------
# Группы
# -----------------------------
class Group(models.Model):
    name = models.CharField(max_length=100)
    schedule = models.CharField(max_length=100, blank=True)
    max_students = models.IntegerField(default=10)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    def str(self):
        return self.name


# -----------------------------
# Студенты
# -----------------------------
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField(default=18)
    email = models.EmailField(default='')
    phone = models.CharField(max_length=20, default='')
    address = models.TextField(blank=True)
    group = models.ForeignKey(Group, on_delete=models.SET_NULL, null=True, blank=True)

    def str(self):
        return self.name


# -----------------------------
# Преподаватели
# -----------------------------

class Teacher(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, default='')
    course = models.CharField(max_length=100, default='')
    experience_years = models.IntegerField(default=0)
    group = models.ForeignKey(Group, on_delete=models.SET_NULL, null=True, blank=True)  # <-- добавили связь

    def str(self):
        return self.name
