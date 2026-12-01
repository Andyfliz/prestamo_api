
from django.core.management.base import BaseCommand
from django.db import transaction

from inventory.models import (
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


class Command(BaseCommand):

    help = "Carga datos ficticios de prueba para SmartConnect"

    @transaction.atomic
    def handle(self, *args, **kwargs):

        self.stdout.write("Cargando datos SmartConnect...")

        # ==========================================
        # PERSONAS
        # ==========================================

        alex, _ = Persona.objects.get_or_create(
            rut="11111111-1",
            defaults={
                "nombre": "Alex",
                "apellido": "Cortes",
                "correo": "alex@smartconnect.cl",
                "telefono": "912345678",
                "activa": True,
            }
        )

        camila, _ = Persona.objects.get_or_create(
            rut="22222222-2",
            defaults={
                "nombre": "Camila",
                "apellido": "Soto",
                "correo": "camila@smartconnect.cl",
                "telefono": "923456789",
                "activa": True,
            }
        )

        diego, _ = Persona.objects.get_or_create(
            rut="33333333-3",
            defaults={
                "nombre": "Diego",
                "apellido": "Muñoz",
                "correo": "diego@smartconnect.cl",
                "telefono": "934567890",
                "activa": True,
            }
        )

        valentina, _ = Persona.objects.get_or_create(
            rut="44444444-4",
            defaults={
                "nombre": "Valentina",
                "apellido": "Rojas",
                "correo": "valentina@smartconnect.cl",
                "telefono": "945678901",
                "activa": True,
            }
        )

        pedro, _ = Persona.objects.get_or_create(
            rut="55555555-5",
            defaults={
                "nombre": "Pedro",
                "apellido": "Diaz",
                "correo": "pedro@smartconnect.cl",
                "telefono": "956789012",
                "activa": True,
            }
        )

        sofia, _ = Persona.objects.get_or_create(
            rut="66666666-6",
            defaults={
                "nombre": "Sofia",
                "apellido": "Perez",
                "correo": "sofia@smartconnect.cl",
                "telefono": "967890123",
                "activa": True,
            }
        )

        # ==========================================
        # TERRENOS
        # ==========================================

        los_robles, _ = Terreno.objects.get_or_create(
            nombre="Condominio Los Robles",
            defaults={
                "direccion": "Av. Los Robles 100",
                "descripcion": "Condominio residencial de prueba",
                "activo": True,
            }
        )

        las_palmeras, _ = Terreno.objects.get_or_create(
            nombre="Condominio Las Palmeras",
            defaults={
                "direccion": "Av. Las Palmeras 250",
                "descripcion": "Conjunto residencial de prueba",
                "activo": True,
            }
        )

        parque_norte, _ = Terreno.objects.get_or_create(
            nombre="Residencial Parque Norte",
            defaults={
                "direccion": "Calle Parque Norte 500",
                "descripcion": "Residencial de prueba",
                "activo": True,
            }
        )

        # ==========================================
        # VIVIENDAS
        # ==========================================

        casa_101, _ = Vivienda.objects.get_or_create(
            terreno=los_robles,
            numero="101",
            defaults={
                "tipo": Vivienda.Tipo.CASA,
                "descripcion": "Casa de prueba 101",
                "activa": True,
            }
        )

        casa_102, _ = Vivienda.objects.get_or_create(
            terreno=los_robles,
            numero="102",
            defaults={
                "tipo": Vivienda.Tipo.CASA,
                "descripcion": "Casa de prueba 102",
                "activa": True,
            }
        )

        depto_201, _ = Vivienda.objects.get_or_create(
            terreno=las_palmeras,
            numero="201",
            defaults={
                "tipo": Vivienda.Tipo.DEPARTAMENTO,
                "descripcion": "Departamento de prueba 201",
                "activa": True,
            }
        )

        casa_301, _ = Vivienda.objects.get_or_create(
            terreno=parque_norte,
            numero="301",
            defaults={
                "tipo": Vivienda.Tipo.CASA,
                "descripcion": "Casa de prueba 301",
                "activa": True,
            }
        )

        # ==========================================
        # PERSONA - VIVIENDA
        # ==========================================

        PersonaVivienda.objects.get_or_create(
            persona=alex,
            vivienda=casa_101,
            defaults={
                "participacion": (
                    PersonaVivienda.Participacion
                    .PROPIETARIO_ADMINISTRADOR
                ),
                "activa": True,
            }
        )

        PersonaVivienda.objects.get_or_create(
            persona=camila,
            vivienda=casa_101,
            defaults={
                "participacion": (
                    PersonaVivienda.Participacion.ARRENDATARIO
                ),
                "activa": True,
            }
        )

        PersonaVivienda.objects.get_or_create(
            persona=diego,
            vivienda=casa_102,
            defaults={
                "participacion": (
                    PersonaVivienda.Participacion.PROPIETARIO
                ),
                "activa": True,
            }
        )

        PersonaVivienda.objects.get_or_create(
            persona=valentina,
            vivienda=depto_201,
            defaults={
                "participacion": (
                    PersonaVivienda.Participacion
                    .PROPIETARIO_ADMINISTRADOR
                ),
                "activa": True,
            }
        )

        PersonaVivienda.objects.get_or_create(
            persona=alex,
            vivienda=depto_201,
            defaults={
                "participacion": (
                    PersonaVivienda.Participacion.ARRENDATARIO
                ),
                "activa": True,
            }
        )

        PersonaVivienda.objects.get_or_create(
            persona=sofia,
            vivienda=casa_301,
            defaults={
                "participacion": (
                    PersonaVivienda.Participacion.RESIDENTE
                ),
                "activa": True,
            }
        )

        # ==========================================
        # ADMINISTRADORES DE TERRENOS
        # ==========================================

        AdministracionTerreno.objects.get_or_create(
            persona=alex,
            terreno=los_robles
        )

        AdministracionTerreno.objects.get_or_create(
            persona=alex,
            terreno=las_palmeras
        )

        AdministracionTerreno.objects.get_or_create(
            persona=valentina,
            terreno=las_palmeras
        )

        # ==========================================
        # TRABAJADORES
        # ==========================================

        TrabajadorTerreno.objects.get_or_create(
            persona=pedro,
            terreno=los_robles,
            defaults={
                "cargo": "Guardia de seguridad",
                "activo": True,
            }
        )

        TrabajadorTerreno.objects.get_or_create(
            persona=pedro,
            terreno=parque_norte,
            defaults={
                "cargo": "Guardia de seguridad",
                "activo": True,
            }
        )

        TrabajadorTerreno.objects.get_or_create(
            persona=sofia,
            terreno=los_robles,
            defaults={
                "cargo": "Personal de mantenimiento",
                "activo": True,
            }
        )

        # ==========================================
        # PUNTOS DE ACCESO
        # ==========================================

        porton_robles, _ = PuntoAcceso.objects.get_or_create(
            terreno=los_robles,
            nombre="Porton Principal",
            defaults={
                "tipo": PuntoAcceso.Tipo.PORTON,
                "descripcion": "Entrada principal",
                "activo": True,
            }
        )

        puerta_robles, _ = PuntoAcceso.objects.get_or_create(
            terreno=los_robles,
            nombre="Puerta Peatonal",
            defaults={
                "tipo": PuntoAcceso.Tipo.PUERTA,
                "descripcion": "Acceso peatonal",
                "activo": True,
            }
        )

        porton_palmeras, _ = PuntoAcceso.objects.get_or_create(
            terreno=las_palmeras,
            nombre="Porton Las Palmeras",
            defaults={
                "tipo": PuntoAcceso.Tipo.PORTON,
                "descripcion": "Entrada principal del conjunto",
                "activo": True,
            }
        )

        porton_norte, _ = PuntoAcceso.objects.get_or_create(
            terreno=parque_norte,
            nombre="Porton Parque Norte",
            defaults={
                "tipo": PuntoAcceso.Tipo.PORTON,
                "descripcion": "Acceso residencial",
                "activo": True,
            }
        )

        # ==========================================
        # CREDENCIALES
        # ==========================================

        rfid_alex, _ = Credencial.objects.get_or_create(
            identificador="RFID-DEMO-001",
            defaults={
                "persona": alex,
                "tipo": Credencial.Tipo.RFID,
                "activa": True,
            }
        )

        rfid_camila, _ = Credencial.objects.get_or_create(
            identificador="RFID-DEMO-002",
            defaults={
                "persona": camila,
                "tipo": Credencial.Tipo.RFID,
                "activa": True,
            }
        )

        rfid_diego, _ = Credencial.objects.get_or_create(
            identificador="RFID-DEMO-003",
            defaults={
                "persona": diego,
                "tipo": Credencial.Tipo.RFID,
                "activa": True,
            }
        )

        rfid_pedro, _ = Credencial.objects.get_or_create(
            identificador="RFID-DEMO-004",
            defaults={
                "persona": pedro,
                "tipo": Credencial.Tipo.RFID,
                "activa": True,
            }
        )

        # ==========================================
        # INTENTOS DE ACCESO DE DEMOSTRACION
        # ==========================================

        IntentoAcceso.objects.get_or_create(
            identificador_recibido=rfid_alex.identificador,
            punto_acceso=porton_robles,
            motivo="Autorización simulada válida para el terreno.",
            defaults={
                "persona": alex,
                "terreno": los_robles,
                "credencial": rfid_alex,
                "medio": IntentoAcceso.Medio.RFID,
                "resultado": IntentoAcceso.Resultado.PERMITIDO,
            }
        )

        IntentoAcceso.objects.get_or_create(
            identificador_recibido=rfid_diego.identificador,
            punto_acceso=porton_palmeras,
            motivo="La persona no tiene autorización para este terreno.",
            defaults={
                "persona": diego,
                "terreno": las_palmeras,
                "credencial": rfid_diego,
                "medio": IntentoAcceso.Medio.RFID,
                "resultado": IntentoAcceso.Resultado.DENEGADO,
            }
        )

        IntentoAcceso.objects.get_or_create(
            identificador_recibido="RFID-DESCONOCIDO-999",
            punto_acceso=porton_norte,
            motivo="Credencial desconocida.",
            defaults={
                "persona": None,
                "terreno": parque_norte,
                "credencial": None,
                "medio": IntentoAcceso.Medio.RFID,
                "resultado": IntentoAcceso.Resultado.DENEGADO,
            }
        )

        self.stdout.write(
            self.style.SUCCESS(
                "SmartConnect: datos ficticios cargados correctamente."
            )
        )

        self.stdout.write("Personas: 6")
        self.stdout.write("Terrenos: 3")
        self.stdout.write("Viviendas: 4")
        self.stdout.write("Puntos de acceso: 4")
        self.stdout.write("Credenciales RFID: 4")
        self.stdout.write("Relaciones de viviendas, administradores y trabajadores creadas.")
        self.stdout.write("Intentos de acceso de demostración registrados.")
