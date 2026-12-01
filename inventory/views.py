
from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied

from django.utils import timezone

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

from .serializers import (
    PersonaSerializer,
    TerrenoSerializer,
    ViviendaSerializer,
    PersonaViviendaSerializer,
    AdministracionTerrenoSerializer,
    TrabajadorTerrenoSerializer,
    PuntoAccesoSerializer,
    CredencialSerializer,
    IntentoAccesoSerializer,
)


# --------------------------------------------------
# PERSONAS
# --------------------------------------------------

class PersonaViewSet(ModelViewSet):

    queryset = Persona.objects.all().order_by("id")

    serializer_class = PersonaSerializer

    permission_classes = [IsAuthenticated]


# --------------------------------------------------
# TERRENOS
# --------------------------------------------------

class TerrenoViewSet(ModelViewSet):

    queryset = Terreno.objects.all().order_by("id")

    serializer_class = TerrenoSerializer

    permission_classes = [IsAuthenticated]


# --------------------------------------------------
# VIVIENDAS
# --------------------------------------------------

class ViviendaViewSet(ModelViewSet):

    queryset = Vivienda.objects.all().order_by("id")

    serializer_class = ViviendaSerializer

    permission_classes = [IsAuthenticated]


# --------------------------------------------------
# PERSONA - VIVIENDA
# --------------------------------------------------

class PersonaViviendaViewSet(ModelViewSet):

    queryset = PersonaVivienda.objects.all().order_by("id")

    serializer_class = PersonaViviendaSerializer

    permission_classes = [IsAuthenticated]

    # Operación de negocio:
    # Asignar una persona a una vivienda.
    #
    # POST /api/persona-viviendas/asignar/

    @action(
        detail=False,
        methods=["post"],
        url_path="asignar"
    )
    def asignar(self, request):

        persona_id = request.data.get("persona")

        vivienda_id = request.data.get("vivienda")

        participacion = request.data.get("participacion")

        if not persona_id or not vivienda_id or not participacion:
            return Response(
                {
                    "error": "Se requiere persona, vivienda y participacion."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            persona = Persona.objects.get(
                id=persona_id,
                activa=True
            )

            vivienda = Vivienda.objects.get(
                id=vivienda_id,
                activa=True
            )

        except (Persona.DoesNotExist, Vivienda.DoesNotExist):
            return Response(
                {
                    "error": "La persona o vivienda no existe o está inactiva."
                },
                status=status.HTTP_404_NOT_FOUND
            )

        # Solo staff o propietario administrador
        # de la vivienda pueden realizar la asignación.
        es_staff = request.user.is_staff

        persona_solicitante = Persona.objects.filter(
            usuario=request.user
        ).first()

        es_administrador_vivienda = False

        if persona_solicitante:
            es_administrador_vivienda = PersonaVivienda.objects.filter(
                persona=persona_solicitante,
                vivienda=vivienda,
                participacion=(
                    PersonaVivienda.Participacion
                    .PROPIETARIO_ADMINISTRADOR
                ),
                activa=True
            ).exists()

        if not es_staff and not es_administrador_vivienda:
            raise PermissionDenied(
                "No tienes permiso para asignar personas a esta vivienda."
            )

        if PersonaVivienda.objects.filter(
            persona=persona,
            vivienda=vivienda
        ).exists():

            return Response(
                {
                    "error": "La persona ya está vinculada a esta vivienda."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = PersonaViviendaSerializer(
            data={
                "persona": persona.id,
                "vivienda": vivienda.id,
                "participacion": participacion,
                "activa": True,
            }
        )

        serializer.is_valid(raise_exception=True)

        serializer.save()

        return Response(
            {
                "mensaje": "Persona asignada correctamente.",
                "asignacion": serializer.data
            },
            status=status.HTTP_201_CREATED
        )


# --------------------------------------------------
# ADMINISTRADORES DE TERRENOS
# --------------------------------------------------

class AdministracionTerrenoViewSet(ModelViewSet):

    queryset = AdministracionTerreno.objects.all().order_by("id")

    serializer_class = AdministracionTerrenoSerializer

    permission_classes = [IsAuthenticated]


# --------------------------------------------------
# TRABAJADORES
# --------------------------------------------------

class TrabajadorTerrenoViewSet(ModelViewSet):

    queryset = TrabajadorTerreno.objects.all().order_by("id")

    serializer_class = TrabajadorTerrenoSerializer

    permission_classes = [IsAuthenticated]


# --------------------------------------------------
# PUNTOS DE ACCESO
# --------------------------------------------------

class PuntoAccesoViewSet(ModelViewSet):

    queryset = PuntoAcceso.objects.all().order_by("id")

    serializer_class = PuntoAccesoSerializer

    permission_classes = [IsAuthenticated]


# --------------------------------------------------
# CREDENCIALES
# --------------------------------------------------

class CredencialViewSet(ModelViewSet):

    queryset = Credencial.objects.all().order_by("id")

    serializer_class = CredencialSerializer

    permission_classes = [IsAuthenticated]


# --------------------------------------------------
# INTENTOS DE ACCESO
# --------------------------------------------------

class IntentoAccesoViewSet(ModelViewSet):

    queryset = IntentoAcceso.objects.all().order_by("-fecha_hora")

    serializer_class = IntentoAccesoSerializer

    permission_classes = [IsAuthenticated]

    # Simulación de solicitud de acceso.
    #
    # POST /api/intentos-acceso/solicitar/
    #
    # No activa ningún dispositivo físico.

    @action(
        detail=False,
        methods=["post"],
        url_path="solicitar"
    )
    def solicitar(self, request):

        punto_id = request.data.get("punto_acceso")

        identificador = request.data.get(
            "identificador",
            ""
        )

        medio = request.data.get("medio")

        if not punto_id or not medio:
            return Response(
                {
                    "error": "Se requiere punto_acceso y medio."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        if medio not in ["RFID", "Aplicacion"]:
            return Response(
                {
                    "error": "El medio debe ser RFID o Aplicacion."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            punto = PuntoAcceso.objects.get(
                id=punto_id,
                activo=True
            )

        except PuntoAcceso.DoesNotExist:
            return Response(
                {
                    "error": "El punto de acceso no existe o está inactivo."
                },
                status=status.HTTP_404_NOT_FOUND
            )

        credencial = None
        persona = None
        resultado = IntentoAcceso.Resultado.DENEGADO
        motivo = "Credencial desconocida."

        if identificador:

            credencial = Credencial.objects.filter(
                identificador=identificador,
                activa=True
            ).select_related("persona").first()

            if credencial:
                persona = credencial.persona

        if persona and persona.activa:

            terreno_id = punto.terreno_id

            tiene_vivienda = PersonaVivienda.objects.filter(
                persona=persona,
                vivienda__terreno_id=terreno_id,
                activa=True,
                vivienda__activa=True
            ).exists()

            administra_terreno = AdministracionTerreno.objects.filter(
                persona=persona,
                terreno_id=terreno_id
            ).exists()

            es_trabajador = TrabajadorTerreno.objects.filter(
                persona=persona,
                terreno_id=terreno_id,
                activo=True
            ).exists()

            if tiene_vivienda or administra_terreno or es_trabajador:

                resultado = IntentoAcceso.Resultado.PERMITIDO

                motivo = "Autorización simulada válida para el terreno."

            else:

                motivo = "La persona no tiene autorización para este terreno."

        # Se guarda el intento incluso si fue rechazado.
        intento = IntentoAcceso.objects.create(
            persona=persona,
            terreno=punto.terreno,
            punto_acceso=punto,
            credencial=credencial,
            identificador_recibido=identificador,
            medio=medio,
            resultado=resultado,
            motivo=motivo,
        )

        serializer = IntentoAccesoSerializer(intento)

        return Response(
            {
                "mensaje": motivo,
                "resultado": resultado,
                "intento": serializer.data
            },
            status=status.HTTP_201_CREATED
        )
