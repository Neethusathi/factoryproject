from rest_framework import serializers
from myapp.models import Shift, Method, Machine, Man

class ShiftSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shift
        fields = '__all__'

class MethodSerializer(serializers.ModelSerializer):
    class Meta:
        model = Method
        fields = '__all__'

class MachineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Machine
        fields = '__all__'

class ManSerializer(serializers.ModelSerializer):
    class Meta:
        model = Man
        fields = '__all__'
