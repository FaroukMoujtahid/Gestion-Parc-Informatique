from django.urls import path
from . import views

urlpatterns = [

    path(
        '',
        views.connexion,
        name='login'
    ),

    path(
        'dashboard/',
        views.dashboard,
        name='dashboard'
    ),

    path(
        'logout/',
        views.deconnexion,
        name='logout'
    ),

    path(
        'materiels/',
        views.liste_materiels,
        name='liste_materiels'
    ),

    path(
        'ajouter-materiel/',
        views.ajouter_materiel,
        name='ajouter_materiel'
    ),

    path(
        'modifier-materiel/<int:id>/',
        views.modifier_materiel,
        name='modifier_materiel'
    ),

    path(
        'supprimer-materiel/<int:id>/',
        views.supprimer_materiel,
        name='supprimer_materiel'
    ),

    path(
        'signup/',
        views.signup,
        name='signup'
    ),


    path(
        'paiements/',
        views.liste_paiements,
        name='liste_paiements'
    ),

    path(
        'effectuer-paiement/',
        views.effectuer_paiement,
        name='effectuer_paiement'
    ),
    path(
    'demander-materiel/<int:id>/',
    views.demander_materiel,
    name='demander_materiel'
    ),
    path(
    'ajouter-reclamation/<int:id>/',
    views.ajouter_reclamation,
    name='ajouter_reclamation'
),
path(
    'valider-demande/<int:id>/',
    views.valider_demande,
    name='valider_demande'
),

path(
    'refuser-demande/<int:id>/',
    views.refuser_demande,
    name='refuser_demande'
),

path(
    'modifier-etat/<int:id>/',
    views.modifier_etat,
    name='modifier_etat'
),
path(
    'ajouter-besoin/',
    views.ajouter_besoin,
    name='ajouter_besoin'
),

path(
    'liste-affectations/',
    views.liste_affectations,
    name='liste_affectations'
),

path(
    'modifier-affectation/<int:id>/',
    views.modifier_affectation,
    name='modifier_affectation'
),

path(
    'supprimer-affectation/<int:id>/',
    views.supprimer_affectation,
    name='supprimer_affectation'
),
]
