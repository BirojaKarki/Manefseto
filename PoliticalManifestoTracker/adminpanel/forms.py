from django import forms
from django.forms import inlineformset_factory
from home.models import Representative, Manifesto, CATEGORY_CHOICES, STATUS_CHOICES

class RepresentativeForm(forms.ModelForm):
    class Meta:
        model = Representative
        fields = [
                'name_en', 'name_ne',
    'profile_image',

    'division_of_labor_en', 'division_of_labor_ne',
    'district_en', 'district_ne',
    'term_duration_en', 'term_duration_ne',

    'social_facebook', 'social_instagram', 'social_twitter',
    'category',

    'party_name_en', 'party_name_ne'
]
        
        widgets = {
            'name': forms.TextInput(attrs={'class': 'border p-2 w-full rounded'}),
            'profile_image': forms.ClearableFileInput(attrs={'class': 'border p-2 w-full rounded'}),
            'division_of_labor': forms.TextInput(attrs={'class': 'border p-2 w-full rounded'}),
            'district': forms.TextInput(attrs={'class': 'border p-2 w-full rounded'}),
            'term_duration': forms.TextInput(attrs={'class': 'border p-2 w-full rounded', 'placeholder': 'e.g., 2022-2027'}),
            'social_facebook': forms.URLInput(attrs={'class': 'border p-2 w-full rounded'}),
            'social_instagram': forms.URLInput(attrs={'class': 'border p-2 w-full rounded'}),
            'social_twitter': forms.URLInput(attrs={'class': 'border p-2 w-full rounded'}),
            'category': forms.Select(choices=CATEGORY_CHOICES, attrs={'class': 'border p-2 w-full rounded'}),
            'party_name': forms.TextInput(attrs={'class': 'border p-2 w-full rounded'}),
        }


class ManifestoForm(forms.ModelForm):
    class Meta:
        model = Manifesto
        fields = [ 'title_en', 'title_ne',
    'subheading_en', 'subheading_ne',
    'details_en', 'details_ne',
    'progress', 'status', 'category']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'border p-2 w-full rounded'}),
            'subheading': forms.Textarea(attrs={'class': 'border p-2 w-full rounded', 'rows': 2}),
            'details': forms.Textarea(attrs={'class': 'border p-2 w-full rounded', 'rows': 3}),
            'progress': forms.NumberInput(attrs={'class': 'border p-2 w-full rounded', 'min': 0, 'max': 100}),
            'status': forms.Select(choices=STATUS_CHOICES, attrs={'class': 'border p-2 w-full rounded'}),
            'category': forms.Select(choices=CATEGORY_CHOICES, attrs={'class': 'border p-2 w-full rounded'}),
        }

# Inline formset: one Representative can have multiple Manifestos
ManifestoFormSet = inlineformset_factory(
    Representative, Manifesto, form=ManifestoForm,
    extra=1, can_delete=True
)