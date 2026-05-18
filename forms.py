from django import forms
from .models import Country

class CountryForm(forms.ModelForm):
    class Meta:
        model = Country
        fields = ['name', 'capital', 'population', 'area', 'continent']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Введіть назву країни'}),
            'capital': forms.TextInput(attrs={'placeholder': 'Введіть столицю'}),
        }