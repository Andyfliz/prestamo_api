
from django.contrib import admin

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


admin.site.register(Persona)
admin.site.register(Terreno)
admin.site.register(Vivienda)
admin.site.register(PersonaVivienda)
admin.site.register(AdministracionTerreno)
admin.site.register(TrabajadorTerreno)
admin.site.register(PuntoAcceso)
admin.site.register(Credencial)
admin.site.register(IntentoAcceso)
