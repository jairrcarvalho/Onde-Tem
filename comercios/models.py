from django.db import models
from django.utils.text import slugify

class Categoria(models.Model):
    nome = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    icone = models.CharField(max_length=40, blank=True, help_text="Emoji ou símbolo, exemplo: ☕")
    ativa = models.BooleanField(default=True)

    class Meta:
        ordering = ["nome"]
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nome)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nome


class Comercio(models.Model):
    nome = models.CharField(max_length=120)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name="comercios")
    descricao = models.TextField(blank=True)
    endereco = models.CharField(max_length=220)
    bairro = models.CharField(max_length=100, blank=True)
    telefone = models.CharField(max_length=30, blank=True)
    whatsapp = models.CharField(max_length=30, blank=True)
    horario_funcionamento = models.TextField(blank=True)
    imagem = models.ImageField(upload_to="comercios/", blank=True, null=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    cidade = models.CharField(max_length=100, default="Tianguá")
    estado = models.CharField(max_length=2, default="CE")
    aprovado = models.BooleanField(default=False)
    destaque = models.BooleanField(default=False)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["nome"]
        verbose_name = "Comércio"
        verbose_name_plural = "Comércios"

    def __str__(self):
        return self.nome

    @property
    def endereco_completo(self):
        partes = [self.endereco, self.bairro, self.cidade, self.estado]
        return ", ".join(p for p in partes if p)
