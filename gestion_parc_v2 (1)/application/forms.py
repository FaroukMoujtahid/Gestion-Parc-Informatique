from django import forms

from .models import Materiel,Affectation


class MaterielForm(forms.ModelForm):

    class Meta:

        model = Materiel

        fields = '__all__'

class AffectationForm(forms.ModelForm):

    class Meta:

        model = Affectation

        fields = '__all__'        