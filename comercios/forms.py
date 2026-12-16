from django import forms
from .models import Comercio

class ComercioForm(forms.ModelForm):
    class Meta:
        model = Comercio
        fields = [
            "nome", "categoria", "descricao", "endereco", "bairro",
            "cidade", "estado", "telefone", "whatsapp",
            "horario_funcionamento", "imagem"
        ]
        widgets = {
            "descricao": forms.Textarea(attrs={"rows": 3}),
            "horario_funcionamento": forms.Textarea(attrs={"rows": 3, "placeholder": "Ex.: Seg a sáb, 7h às 18h"}),
        }
