from rest_framework import serializers
from rest_framework.serializers import ModelSerializer
from .models import *


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField()
    email = serializers.EmailField(required=False)
    password = serializers.CharField()
    password2 = serializers.CharField()


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()



class GanreSerializer(ModelSerializer):
    class Meta:
        model = Ganre
        fields = '__all__'



class AuthorsSerializer(ModelSerializer):
    class Meta:
        model = Authors
        fields = '__all__'




class BookSerializer(ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'



class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'
        read_only_fields = ['user', 'total_price', 'created_at']