from django.contrib import admin
from .models import *

admin.site.register(Departement)
admin.site.register(Profile)
admin.site.register(Materiel)
admin.site.register(Demande)
admin.site.register(Affectation)
admin.site.register(Panne)
admin.site.register(Paiement)
admin.site.register(Reclamation)
admin.site.register(Besoin)

admin.site.site_header = 'Administration Gestion Parc Informatique'
admin.site.site_title = 'Gestion Parc Admin'
admin.site.index_title = 'Console administrative du parc informatique'
