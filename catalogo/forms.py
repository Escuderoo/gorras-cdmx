from django import forms
from .models import Gorra


class GorraForm(forms.ModelForm):
    class Meta:
        model = Gorra
        fields = ['nombre', 'marca', 'categoria', 'talla', 'color', 'precio', 'stock', 'descripcion', 'imagen']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. 59FIFTY NY Yankees'}),
            'marca': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. New Era'}),
            'categoria': forms.Select(attrs={'class': 'form-select'}),
            'talla': forms.Select(attrs={'class': 'form-select'}),
            'color': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Negro / Dorado'}),
            'precio': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'imagen': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }