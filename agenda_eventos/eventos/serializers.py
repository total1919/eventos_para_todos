from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from .models import Categoria, Etiqueta, Evento

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nombre']

class RegistroSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True, label="Confirmar contraseña")

    class Meta:
        model = User
        fields = ('username', 'password', 'password2', 'email', 'id')

    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError({"password2": ["Las contraseñas no coinciden."]})
        return data

    def create(self, validated_data):
        validated_data.pop('password2')
        return User.objects.create_user(**validated_data)

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']

class EtiquetaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Etiqueta
        fields = ['id', 'nombre']

class EventoSerializer(serializers.ModelSerializer):
    categoria_detalle = CategoriaSerializer(source='categoria', read_only=True)
    etiquetas_detalle = EtiquetaSerializer(source='etiquetas', many=True, read_only=True)
    organizador = serializers.ReadOnlyField(source = 'organizador.username')

    class Meta:
        model = Evento
        fields = ['id', 'titulo', 'descripcion', 'lugar','categoria' ,'categoria_detalle','etiquetas', 'etiquetas_detalle', 'organizador']

    def validate_titulo(self, value):
        if len(value.strip()) <3:
            raise serializers.ValidationError(' El titulo debe tener al menos 3 caracteres.')
        return value.strip()

    def validate_descripcion(self, value):
        if  len(value.strip()) < 10:
            raise serializers.ValidationError("describe el evento con al menos 10 caracteres")
        return value.strip()