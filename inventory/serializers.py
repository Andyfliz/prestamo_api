
from rest_framework import serializers
from .models import (
    Persona,
    Terreno,
    Vivienda,
    PersonaVivienda,
    AdministracionTerreno,
    TrabajadorTerreno,
    PuntoAcceso,
    Credencial,
    IntentoAcceso,
)


# --------------------------------------------------
# PERSONAS
# --------------------------------------------------

class PersonaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Persona
        fields = "__all__"


# --------------------------------------------------
# TERRENOS
# --------------------------------------------------

class TerrenoSerializer(serializers.ModelSerializer):

    class Meta:
        model = Terreno
        fields = "__all__"


# --------------------------------------------------
# VIVIENDAS
# --------------------------------------------------

class ViviendaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Vivienda
        fields = "__all__"


# --------------------------------------------------
# PERSONA - VIVIENDA
# --------------------------------------------------

class PersonaViviendaSerializer(serializers.ModelSerializer):

    class Meta:
        model = PersonaVivienda
        fields = "__all__"


# --------------------------------------------------
# ADMINISTRACION DE TERRENOS
# --------------------------------------------------

class AdministracionTerrenoSerializer(serializers.ModelSerializer):

    class Meta:
        model = AdministracionTerreno
        fields = "__all__"


# --------------------------------------------------
# TRABAJADORES
# --------------------------------------------------

class TrabajadorTerrenoSerializer(serializers.ModelSerializer):

    class Meta:
        model = TrabajadorTerreno
        fields = "__all__"


# --------------------------------------------------
# PUNTOS DE ACCESO
# --------------------------------------------------

class PuntoAccesoSerializer(serializers.ModelSerializer):

    class Meta:
        model = PuntoAcceso
        fields = "__all__"


# --------------------------------------------------
# CREDENCIALES
# --------------------------------------------------

class CredencialSerializer(serializers.ModelSerializer):

    class Meta:
        model = Credencial
        fields = "__all__"


# --------------------------------------------------
# HISTORIAL DE ACCESO
# --------------------------------------------------

class IntentoAccesoSerializer(serializers.ModelSerializer):

    class Meta:
        model = IntentoAcceso
        fields = "__all__"
        read_only_fields = (
            "persona",
            "terreno",
            "credencial",
            "resultado",
            "motivo",
            "fecha_hora",
        )
