from django import forms
from .models import Project


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['name', 'description', 'color']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Название проекта'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Описание (необязательно)'}),
            'color': forms.Select(attrs={'class': 'form-select'}),
        }
        labels = {
            'name': 'Название',
            'description': 'Описание',
            'color': 'Цвет-метка',
        }
