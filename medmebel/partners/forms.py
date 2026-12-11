from django import forms
from .models import Partner


class PartnerForm(forms.ModelForm):
    class Meta:
        model = Partner
        fields = ['name', 'partner_type', 'rating', 'legal_address',
                  'director_full_name', 'phone', 'email', 'logo']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Наименование'}),
            'rating': forms.NumberInput(attrs={'min': 0}),
            'legal_address': forms.TextInput(attrs={'placeholder': 'Юридический адрес'}),
            'director_full_name': forms.TextInput(attrs={'placeholder': 'ФИО директора'}),
            'phone': forms.TextInput(attrs={'placeholder': '+7 ___ ___ __ __'}),
            'email': forms.EmailInput(attrs={'placeholder': 'email@example.com'}),
        }

    def clean_rating(self):
        rating = self.cleaned_data['rating']
        if rating < 0:
            raise forms.ValidationError('Рейтинг должен быть целым неотрицательным числом')
        return rating