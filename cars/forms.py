from django import forms
from .models import Car

class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = ["category", "name", "brand", "model_year", "price_per_day", "available", "image"]
        widgets = {
            "category":forms.Select(attrs={'class':'form-control'}),
            "name":forms.TextInput(attrs={'class':'form-control'}),
            "brand":forms.TextInput(attrs = {'class':'form-control'}),
            "model_year":forms.NumberInput(attrs = {'class':'form-control'}),
            "price_per_day":forms.NumberInput(attrs={'class':'form-control'}),
            "available":forms.CheckboxInput(attrs={'class':'form-check-input'}),
            "image":forms.FileInput(attrs = {'class':'form-control-file'})      
        }
        