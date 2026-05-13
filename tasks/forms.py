from django import forms
from .models import Task
from projects.models import Project


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'project', 'status', 'priority', 'due_date', 'assignee']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Название задачи'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'project': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'priority': forms.Select(attrs={'class': 'form-select'}),
            'due_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'assignee': forms.Select(attrs={'class': 'form-select'}),
        }
        labels = {
            'title': 'Название',
            'description': 'Описание',
            'project': 'Проект',
            'status': 'Статус',
            'priority': 'Приоритет',
            'due_date': 'Срок выполнения',
            'assignee': 'Исполнитель',
        }

    def __init__(self, user, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['project'].queryset = Project.objects.filter(owner=user)
        self.fields['assignee'].required = False
        self.fields['assignee'].empty_label = '— не назначен —'
