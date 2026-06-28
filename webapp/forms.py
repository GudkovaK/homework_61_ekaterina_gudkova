from django import forms
from django.core.exceptions import ValidationError
from webapp.models import Status, Type, Issue, Project
from django.contrib.auth.models import User

def validate_summary_length(value):
    if len(value) < 5:
        raise ValidationError('Краткое описание должно быть не менее 5 символов.')

def validate_no_numbers_in_summary(value):
    if any(char.isdigit() for char in value):
        raise ValidationError('Краткое описание не должно содержать цифры.')

class IssueForm(forms.ModelForm):
    status = forms.ModelChoiceField(
        queryset=Status.objects.all(),
        label='Статус'
    )
    type = forms.ModelMultipleChoiceField(
        queryset=Type.objects.all(),
        label='Тип'
    )
    summary = forms.CharField(
        label='Краткое описание',
        validators=[validate_summary_length, validate_no_numbers_in_summary]
    )
    class Meta:
        model = Issue
        fields = ['summary', 'description','status', 'type']

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['name', 'description', 'start_date', 'end_date']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }

class ProjectUserForm(forms.Form):
    users = forms.ModelMultipleChoiceField(
        queryset=User.objects.all(),
        label='Пользователи',
        required=False
    )