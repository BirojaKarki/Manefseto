from modeltranslation.translator import translator, TranslationOptions
from .models import Manifesto, Representative


# ----------------- REPRESENTATIVE TRANSLATION -----------------
class RepresentativeTranslationOptions(TranslationOptions):
    fields = (
        'name',
        'division_of_labor',
        'district',
        'term_duration',
        'party_name',
    )


# ----------------- MANIFESTO TRANSLATION -----------------
class ManifestoTranslationOptions(TranslationOptions):
    fields = (
        'title',
        'subheading',
        'details',
    )


translator.register(Representative, RepresentativeTranslationOptions)
translator.register(Manifesto, ManifestoTranslationOptions)