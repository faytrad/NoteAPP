from django import forms
from .models import Checklist, Photo

class ChecklistForm(forms.ModelForm):
    class Meta:
        model = Checklist
        fields = ['content', 'is_done', 'priority']

class PhotoForm(forms.ModelForm):
    class Meta:
        model = Photo
        fields = ['url']