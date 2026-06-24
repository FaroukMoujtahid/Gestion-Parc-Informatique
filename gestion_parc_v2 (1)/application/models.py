from django.db import models
from django.contrib.auth.models import User


class Departement(models.Model):

    nomDepartement = models.CharField(
        max_length=100
    )

    def __str__(self):

        return self.nomDepartement


class Profile(models.Model):

    ROLE_CHOICES = [

        ('Admin', 'Admin'),

        ('ChefDepartement', 'ChefDepartement'),

        ('Technicien', 'Technicien'),

        ('Utilisateur', 'Utilisateur'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    role = models.CharField(
        max_length=50,
        choices=ROLE_CHOICES,
        default='Utilisateur'
    )

    departement = models.ForeignKey(
        Departement,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    def __str__(self):

        return self.user.username


class Materiel(models.Model):

    ETAT_CHOICES = [

        ('Disponible', 'Disponible'),

        ('Affecte', 'Affecte'),

        ('En panne', 'En panne'),

        ('Maintenance', 'Maintenance'),
    ]

    nomMateriel = models.CharField(
        max_length=100
    )

    typeMateriel = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    etat = models.CharField(
        max_length=50,
        choices=ETAT_CHOICES,
        default='Disponible'
    )

    dateAchat = models.DateField(
        null=True,
        blank=True
    )

    descriptionMateriel = models.TextField(
        null=True,
        blank=True
    )
    tarifJournalier = models.DecimalField(
    max_digits=10,
    decimal_places=2,
    default=0
    )

    def __str__(self):

        return self.nomMateriel


class Demande(models.Model):

    TYPE_CHOICES = [

        ('DemandeMateriel',
         'DemandeMateriel'),

        ('Probleme', 'Probleme'),
    ]

    STATUT_CHOICES = [

        ('En attente', 'En attente'),

        ('Validee', 'Validee'),

        ('Refusee', 'Refusee'),

        ('Cloturee', 'Cloturee'),
    ]

    idUtilisateur = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    idMateriel = models.ForeignKey(
        Materiel,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    typeDemande = models.CharField(
        max_length=50,
        choices=TYPE_CHOICES
    )

    descriptionDemande = models.TextField()

    statut = models.CharField(
        max_length=50,
        choices=STATUT_CHOICES,
        default='En attente'
    )

    dateDemande = models.DateField()

    duree = models.IntegerField(
        default=1
    )

    def __str__(self):

        return f"Demande N°{self.id} - {self.dateDemande}"


class Affectation(models.Model):

    STATUT_CHOICES = [

        ('Actif', 'Actif'),

        ('Termine', 'Termine'),
    ]

    idUtilisateur = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    idMateriel = models.ForeignKey(
        Materiel,
        on_delete=models.CASCADE
    )

    dateAffectation = models.DateField()

    dateRetour = models.DateField(
        null=True,
        blank=True
    )

    statut = models.CharField(
        max_length=50,
        choices=STATUT_CHOICES,
        default='Actif'
    )

    def __str__(self):

        return f"Affectation N°{self.id} - {self.dateAffectation}"


class Historique(models.Model):

    action = models.CharField(
        max_length=255
    )

    dateAction = models.DateTimeField(
        auto_now_add=True
    )

    utilisateur = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    def __str__(self):

        return self.action


class Panne(models.Model):

    STATUT_CHOICES = [

        ('Non traitee',
         'Non traitee'),

        ('En cours', 'En cours'),

        ('Reparee', 'Reparee'),
    ]

    idDemande = models.ForeignKey(
        Demande,
        on_delete=models.CASCADE
    )

    idMateriel = models.ForeignKey(
        Materiel,
        on_delete=models.CASCADE
    )

    descriptionPanne = models.TextField()

    diagnostic = models.TextField(
        null=True,
        blank=True
    )

    solution = models.TextField(
        null=True,
        blank=True
    )

    statutPanne = models.CharField(
        max_length=50,
        choices=STATUT_CHOICES,
        default='Non traitee'
    )
    dateCreation = models.DateField(
    auto_now_add=True,
    null=True
)

    def __str__(self):

        return f"Panne N°{self.id} - {self.statutPanne}"
    

class Paiement(models.Model):

    STATUT_CHOICES = [
        ('En attente', 'En attente'),
        ('Paye', 'Paye'),
        ('Refuse', 'Refuse'),
    ]

    utilisateur = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    montant = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    datePaiement = models.DateTimeField(
        auto_now_add=True
    )

    statut = models.CharField(
        max_length=20,
        choices=STATUT_CHOICES,
        default='En attente'
    )

    description = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )
    demande = models.ForeignKey(
    Demande,
    on_delete=models.CASCADE,
    null=True,
    blank=True
)

    def __str__(self):
        return f"{self.utilisateur.username} - {self.montant}"  
    

class Reclamation(models.Model):

    utilisateur = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    materiel = models.ForeignKey(
        Materiel,
        on_delete=models.CASCADE
    )

    description = models.TextField()

    dateCreation = models.DateTimeField(
        auto_now_add=True
    )

    statut = models.CharField(
        max_length=50,
        default='Nouvelle'
    )

    def __str__(self):
        return self.description    
    

class Besoin(models.Model):

    utilisateur = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    description = models.TextField()

    dateCreation = models.DateField(
        auto_now_add=True
    )

    def __str__(self):

        return f"Besoin {self.id} - {self.utilisateur.username}"    
    
