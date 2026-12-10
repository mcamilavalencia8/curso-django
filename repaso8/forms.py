from datetime import date
from django import forms
from .models import Reserva

class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ['titulo_libro', 'nombre', 'fecha',]
        widgets = {'fecha': forms.DateInput(attrs={'type': 'date'})}

#validacion
    def clean_fecha(self):
        fecha = self.cleaned_data['fecha']
        if fecha.date() < date.today():
            raise forms.ValidationError(
                'La fecha no puede ser anterior a la actual.'
        )
        return fecha