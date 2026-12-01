
from django.db import models
from django.contrib.auth.models import User


# --------------------------------------------------
# PERSONAS
# --------------------------------------------------

class Persona(models.Model):

    usuario = models.OneToOneField(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="persona"
    )

    rut = models.CharField(max_length=12, unique=True)

    nombre = models.CharField(max_length=100)

    apellido = models.CharField(max_length=100)

    correo = models.EmailField(unique=True)

    telefono = models.CharField(max_length=20, blank=True)

    activa = models.BooleanField(default=True)

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


# --------------------------------------------------
# TERRENOS
# --------------------------------------------------

class Terreno(models.Model):

    nombre = models.CharField(max_length=150)

    direccion = models.CharField(max_length=255)

    descripcion = models.TextField(blank=True)

    activo = models.BooleanField(default=True)

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre


# --------------------------------------------------
# ADMINISTRADORES DE TERRENOS
# --------------------------------------------------

class AdministracionTerreno(models.Model):

    persona = models.ForeignKey(
        Persona,
        on_delete=models.CASCADE,
        related_name="terrenos_administrados"
    )

    terreno = models.ForeignKey(
        Terreno,
        on_delete=models.CASCADE,
        related_name="administradores"
    )

    fecha_asignacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("persona", "terreno")

    def __str__(self):
        return f"{self.persona} administra {self.terreno}"


# --------------------------------------------------
# VIVIENDAS
# --------------------------------------------------

class Vivienda(models.Model):

    class Tipo(models.TextChoices):
        CASA = "Casa", "Casa"
        DEPARTAMENTO = "Departamento", "Departamento"

    terreno = models.ForeignKey(
        Terreno,
        on_delete=models.CASCADE,
        related_name="viviendas"
    )

    numero = models.CharField(max_length=30)

    tipo = models.CharField(
        max_length=20,
        choices=Tipo.choices
    )

    descripcion = models.TextField(blank=True)

    activa = models.BooleanField(default=True)

    class Meta:
        unique_together = ("terreno", "numero")

    def __str__(self):
        return f"{self.tipo} {self.numero} - {self.terreno}"


# --------------------------------------------------
# RELACIÓN PERSONA - VIVIENDA
# --------------------------------------------------

class PersonaVivienda(models.Model):

    class Participacion(models.TextChoices):
        PROPIETARIO_ADMINISTRADOR = (
            "Propietario administrador",
            "Propietario administrador"
        )

        PROPIETARIO = (
            "Propietario",
            "Propietario"
        )

        ARRENDATARIO = (
            "Arrendatario",
            "Arrendatario"
        )

        RESIDENTE = (
            "Residente",
            "Residente"
        )

    persona = models.ForeignKey(
        Persona,
        on_delete=models.CASCADE,
        related_name="vinculos_vivienda"
    )

    vivienda = models.ForeignKey(
        Vivienda,
        on_delete=models.CASCADE,
        related_name="personas_vinculadas"
    )

    participacion = models.CharField(
        max_length=40,
        choices=Participacion.choices
    )

    fecha_asignacion = models.DateTimeField(auto_now_add=True)

    activa = models.BooleanField(default=True)

    class Meta:
        unique_together = ("persona", "vivienda")

    def __str__(self):
        return f"{self.persona} - {self.vivienda} - {self.participacion}"


# --------------------------------------------------
# TRABAJADORES DEL TERRENO
# --------------------------------------------------

class TrabajadorTerreno(models.Model):

    persona = models.ForeignKey(
        Persona,
        on_delete=models.CASCADE,
        related_name="trabajos"
    )

    terreno = models.ForeignKey(
        Terreno,
        on_delete=models.CASCADE,
        related_name="trabajadores"
    )

    cargo = models.CharField(max_length=100)

    fecha_asignacion = models.DateTimeField(auto_now_add=True)

    activo = models.BooleanField(default=True)

    class Meta:
        unique_together = ("persona", "terreno")

    def __str__(self):
        return f"{self.persona} - {self.cargo} - {self.terreno}"


# --------------------------------------------------
# PUNTOS DE ACCESO
# --------------------------------------------------

class PuntoAcceso(models.Model):

    class Tipo(models.TextChoices):
        PUERTA = "Puerta", "Puerta"
        PORTON = "Porton", "Portón"
        BARRERA = "Barrera", "Barrera"

    terreno = models.ForeignKey(
        Terreno,
        on_delete=models.CASCADE,
        related_name="puntos_acceso"
    )

    nombre = models.CharField(max_length=100)

    tipo = models.CharField(
        max_length=20,
        choices=Tipo.choices
    )

    descripcion = models.TextField(blank=True)

    activo = models.BooleanField(default=True)

    class Meta:
        unique_together = ("terreno", "nombre")

    def __str__(self):
        return f"{self.nombre} - {self.terreno}"


# --------------------------------------------------
# CREDENCIALES
# --------------------------------------------------

class Credencial(models.Model):

    class Tipo(models.TextChoices):
        RFID = "RFID", "RFID"
        APLICACION = "Aplicacion", "Aplicación"

    persona = models.ForeignKey(
        Persona,
        on_delete=models.CASCADE,
        related_name="credenciales"
    )

    identificador = models.CharField(
        max_length=150,
        unique=True
    )

    tipo = models.CharField(
        max_length=20,
        choices=Tipo.choices
    )

    activa = models.BooleanField(default=True)

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.tipo} - {self.persona}"


# --------------------------------------------------
# INTENTOS DE ACCESO
# --------------------------------------------------

class IntentoAcceso(models.Model):

    class Resultado(models.TextChoices):
        PERMITIDO = "Permitido", "Permitido"
        DENEGADO = "Denegado", "Denegado"

    class Medio(models.TextChoices):
        RFID = "RFID", "RFID"
        APLICACION = "Aplicacion", "Aplicación"

    persona = models.ForeignKey(
        Persona,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="intentos_acceso"
    )

    terreno = models.ForeignKey(
        Terreno,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="intentos_acceso"
    )

    punto_acceso = models.ForeignKey(
        PuntoAcceso,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="intentos_acceso"
    )

    credencial = models.ForeignKey(
        Credencial,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="intentos_acceso"
    )

    identificador_recibido = models.CharField(
        max_length=150,
        blank=True
    )

    medio = models.CharField(
        max_length=20,
        choices=Medio.choices
    )

    resultado = models.CharField(
        max_length=20,
        choices=Resultado.choices
    )

    motivo = models.CharField(
        max_length=255
    )

    fecha_hora = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.resultado} - {self.fecha_hora}"
