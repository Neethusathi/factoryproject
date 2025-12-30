from django.db import models
from django.contrib.auth.models import User


class Shift(models.Model):
    name = models.CharField(max_length=50)
    start_time = models.TimeField()
    end_time = models.TimeField()
class Man(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone_number = models.CharField(max_length=15)
    role = models.CharField(max_length=50)
    shift = models.ForeignKey(Shift, on_delete=models.SET_NULL, null=True)
class Machine(models.Model):
    CHOICES = (
        ('working', 'Working'),
        ('idle', 'Idle'),
        ('maintenance', 'Maintenance'),
    )

    name = models.CharField(max_length=100)
    machine_id = models.CharField(max_length=50, unique=True)
    type = models.CharField(max_length=50)
    status = models.CharField(max_length=20, choices=CHOICES)
class Material(models.Model):
    name = models.CharField(max_length=100)
    material_id = models.CharField(max_length=50, unique=True)
    category = models.CharField(max_length=50)
class Method(models.Model):
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=50, null=True, blank=True)
    responsible_man = models.ForeignKey(Man, on_delete=models.CASCADE)
    machines = models.ManyToManyField(Machine)
    materials = models.ManyToManyField(Material)
class MachineUsage(models.Model):
    man = models.ForeignKey(Man, on_delete=models.CASCADE)
    machine = models.ForeignKey(Machine, on_delete=models.CASCADE)
    method = models.ForeignKey(Method, on_delete=models.CASCADE)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()