from .models import Profile
from datetime import date
from .forms import MaterielForm, AffectationForm
from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth import (
    authenticate,
    login,
    logout
)

from django.contrib.auth.models import User

from django.contrib.auth.decorators import (
    login_required
)

from .models import *

from .forms import MaterielForm


def connexion(request):

    if request.method == 'POST':

        username = request.POST['username']

        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            if user is not None:

                login(request, user)

                return redirect('dashboard')

    return render(request, 'login.html')


def signup(request):

    departements = Departement.objects.all()

    if request.method == 'POST':

        nom = request.POST.get('nom')
        prenom = request.POST.get('prenom')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        role = request.POST.get('role')
        departement_id = request.POST.get('departement')

        

        if not username or not email or not password or not role or not departement_id:

            return render(
                request,
                'signup.html',
                {
                    'departements': departements,
                    'erreur': 'Tous les champs sont obligatoires'
                }
            )

        if not User.objects.filter(
            username=username
        ).exists():

            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=prenom,
                last_name=nom
            )

            departement = Departement.objects.get(
                id=departement_id
            )

            Profile.objects.create(
                user=user,
                role=role,
                departement=departement
            )

            return redirect('login')

    return render(
        request,
        'signup.html',
        {
            'departements': departements
        }
    )

def deconnexion(request):

    logout(request)

    return redirect('login')


@login_required
def dashboard(request):
    

    profile = Profile.objects.get(
        user=request.user
    )

    contexte = {
        'role': profile.role,
        'materiels': Materiel.objects.all(),
        'demandes': Demande.objects.all(),
        'pannes': Panne.objects.all(),
        'nombre_materiels': Materiel.objects.count(),
        'nombre_utilisateurs': User.objects.count(),
        'nombre_pannes': Materiel.objects.filter(etat='En panne').count(),
        'paiements': Paiement.objects.all(),
        'reclamations': Reclamation.objects.all(),
        'affectations': Affectation.objects.all(),
        'besoins': Besoin.objects.all()
    }

    return render(
        request,
        'dashboard.html',
        contexte
    )



@login_required
def liste_materiels(request):

    materiels = Materiel.objects.all()

    return render(
        request,
        'liste_materiels.html',
        {'materiels': materiels}
    )


@login_required
def ajouter_materiel(request):

    profile = Profile.objects.get(user=request.user)
    if profile.role != 'Admin':
        return redirect('dashboard')

    form = MaterielForm(
        request.POST or None
    )

    if form.is_valid():

        form.save()

        return redirect(
            'liste_materiels'
        )

    return render(
        request,
        'ajouter_materiel.html',
        {'form': form}
    )


@login_required
def modifier_etat(request, id):

    profile = Profile.objects.get(
        user=request.user
    )

    if profile.role != 'Technicien':
        return redirect('dashboard')

    materiel = Materiel.objects.get(id=id)

    if request.method == 'POST':

        materiel.etat = request.POST.get(
            'etat'
        )

        materiel.save()

        return redirect('dashboard')

    return render(
        request,
        'modifier_etat.html',
        {
            'materiel': materiel
        }
    )

@login_required
def supprimer_materiel(request, id):

    materiel = get_object_or_404(
        Materiel,
        id=id
    )

    materiel.delete()

    return redirect(
        'liste_materiels'
    )

@login_required
def liste_paiements(request):

    profile = Profile.objects.get(
    user=request.user
)

    if profile.role != 'Admin':
        return redirect('dashboard')

    paiements = Paiement.objects.all()

    return render(
        request,
        'paiements.html',
        {
            'paiements': paiements
        }
    )
@login_required
def effectuer_paiement(request):

    if request.method == 'POST':

        paiement_id = request.POST.get('paiement_id')
        numero_carte = request.POST.get('numero_carte')
        code_carte = request.POST.get('code_carte')
        if (
            not numero_carte.isdigit()
            or not code_carte.isdigit()
            or len(numero_carte) > 20
            or len(code_carte) > 4
        ):
            return redirect('effectuer_paiement')

        if numero_carte and code_carte:

            paiement = Paiement.objects.get(
                id=paiement_id,
                utilisateur=request.user
            )

            paiement.statut = 'Paye'
            paiement.save()

            return redirect('dashboard')

    paiements = Paiement.objects.filter(
        utilisateur=request.user,
        statut='En attente'
    )

    return render(
        request,
        'effectuer_paiement.html',
        {
            'paiements': paiements
        }
    )   

@login_required
def demander_materiel(request, id):

    materiel = Materiel.objects.get(id=id)

    if request.method == 'POST':

        date_demande = request.POST.get(
            'dateDemande'
        )

        duree = int(
            request.POST.get('duree')
        )

        if date_demande < str(date.today()):

            return render(
                request,
                'demander_materiel.html',
                {
                    'materiel': materiel,
                    'erreur': 'La date doit être supérieure ou égale à aujourd’hui'
                }
            )

        if duree > 90:

            return render(
                request,
                'demander_materiel.html',
                {
                    'materiel': materiel,
                    'erreur': 'La durée maximale est 90 jours'
                }
            )

        Demande.objects.create(
            idUtilisateur=request.user,
            idMateriel=materiel,
            typeDemande='DemandeMateriel',
            descriptionDemande='Demande de matériel',
            dateDemande=date_demande,
            duree=duree
        )

        return redirect('dashboard')

    return render(
        request,
        'demander_materiel.html',
        {
            'materiel': materiel
        }
    )
@login_required
def valider_demande(request, id):

    demande = Demande.objects.get(
        id=id
    )

    demande.statut = 'Validee'

    demande.save()

    Affectation.objects.create(
        idUtilisateur=demande.idUtilisateur,
        idMateriel=demande.idMateriel,
        dateAffectation=date.today()
    )
    montant_total = (
    demande.idMateriel.tarifJournalier
    * demande.duree
)

    Paiement.objects.create(
    utilisateur=demande.idUtilisateur,
    demande=demande,
    montant=montant_total,
    statut='En attente'
)

    return redirect('dashboard')

@login_required
def refuser_demande(request, id):

    demande = Demande.objects.get(
        id=id
    )

    demande.statut = 'Refusee'

    demande.save()

    return redirect('dashboard')


@login_required
def modifier_materiel(request, id):

    materiel = get_object_or_404(Materiel, id=id)
    form = MaterielForm(request.POST or None, instance=materiel)

    if form.is_valid():
        form.save()
        return redirect('liste_materiels')

    return render(
        request,
        'modifier_materiel.html',
        {
            'form': form,
            'materiel': materiel
        }
    )

@login_required
def ajouter_reclamation(request, id):

    materiel = Materiel.objects.get(id=id)

    if request.method == 'POST':

        Reclamation.objects.create(
            utilisateur=request.user,
            materiel=materiel,
            description=request.POST.get(
                'description'
            )
        )

        return redirect('dashboard')

    return render(
        request,
        'reclamation.html',
        {
            'materiel': materiel
        }
    )


@login_required
def ajouter_besoin(request):

    message = ""

    if request.method == "POST":

        description = request.POST.get("description")

        Besoin.objects.create(
            utilisateur=request.user,
            description=description
        )

        message = "Merci, votre demande a été envoyée."

    return render(
        request,
        "ajouter_besoin.html",
        {
            "message": message
        }
    )

@login_required
def liste_affectations(request):

    affectations = Affectation.objects.all()

    return render(
        request,
        'liste_affectations.html',
        {
            'affectations': affectations
        }
    )

@login_required
def modifier_affectation(request, id):

    affectation = get_object_or_404(
        Affectation,
        id=id
    )

    form = AffectationForm(
        request.POST or None,
        instance=affectation
    )

    if form.is_valid():

        form.save()

        return redirect('dashboard')

    return render(
        request,
        'modifier_affectation.html',
        {
            'form': form
        }
    )


@login_required
def supprimer_affectation(request, id):

    affectation = get_object_or_404(
        Affectation,
        id=id
    )

    affectation.delete()

    return redirect('dashboard')