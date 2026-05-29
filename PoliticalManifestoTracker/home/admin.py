from django.contrib import admin

# Register your models here.
from modeltranslation.admin import TranslationAdmin

class RepresentativeAdmin(TranslationAdmin):
    pass

class ManifestoAdmin(TranslationAdmin):
    pass