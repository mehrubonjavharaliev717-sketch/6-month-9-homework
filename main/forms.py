from django import forms

from .models import Category, News


class NewForm(forms.ModelForm):
    class Meta:
        model = News
        # fields = "__all__"
        fields = ['name', 'content', 'image', 'category']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control'
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'category': forms.Select(attrs={
                'class': 'form-select'
            }),
        }
        labels = {
            'name': 'Nomi',
            'content': 'Matn',
            'image': 'Rasm',
            'category': 'Category'
        }