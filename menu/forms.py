from django import forms
from .models import MenuCategory, MenuItem

class MenuCategoryForm(forms.ModelForm):
    class Meta:
        model = MenuCategory
        fields = ['restaurant', 'name', 'description']

        widgets = {
            'restaurant':forms.Select(attrs = {'class':'form-control'}),
            'name':forms.TextInput(attrs = {'class':'form-control'}),
            'description':forms.Textarea(attrs = {'class':'form-control'})
        }

class MenuItemForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = ['category', 'name', 'description', 'price', 'image', 'is_available']

        widgets = {
            'category':forms.Select(attrs = {'class':'form-control'}),
            'name':forms.TextInput(attrs = {'class':'form-control'}),
            'description':forms.Textarea(attrs = {'class':'form-control'}),
            'price':forms.NumberInput(attrs = {'class':'form-control'}),
            'image':forms.FileInput(attrs = {'class':'form-input-file'}),
            'is_available':forms.CheckboxInput(attrs = {'class':'form-check-input'})
        }
