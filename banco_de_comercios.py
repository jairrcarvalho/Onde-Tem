
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from django.utils.text import slugify
from comercios.models import Categoria, Comercio


categorias = [
    {
        "nome": "Mercados e Mercearias",
        "icone": "🛒",
        "comercios": ["Mercantil São José", "Supermercado Econômico"]
    },
    {
        "nome": "Açougues",
        "icone": "🥩",
        "comercios": ["Açougue Boi Bom", "Casa de Carnes Central"]
    },
    {
        "nome": "Padarias",
        "icone": "🥖",
        "comercios": ["Padaria Pão Quente", "Panificadora Sabor"]
    },
    {
        "nome": "Cafeterias",
        "icone": "☕",
        "comercios": ["Café da Praça", "Cafeteria Aroma"]
    },
    {
        "nome": "Restaurantes",
        "icone": "🍽️",
        "comercios": ["Restaurante Sabor Caseiro", "Cantinho Nordestino"]
    },
    {
        "nome": "Farmácias",
        "icone": "💊",
        "comercios": ["Farmácia Saúde", "Drogaria Popular"]
    },
    {
        "nome": "Lojas de Roupas",
        "icone": "👕",
        "comercios": ["Moda Atual", "Estilo Fashion"]
    },
    {
        "nome": "Oficinas",
        "icone": "🔧",
        "comercios": ["Oficina do João", "Auto Center Ibiapaba"]
    },
    {
        "nome": "Salões de Beleza",
        "icone": "✂️",
        "comercios": ["Espaço Beleza", "Studio Elegance"]
    },
    {
        "nome": "Pet Shops",
        "icone": "🐾",
        "comercios": ["Pet Amigo", "Mundo Animal"]
    }
]


for dados in categorias:

    categoria, criada = Categoria.objects.update_or_create(
        nome=dados["nome"],
        defaults={
            "slug": slugify(dados["nome"]),
            "icone": dados["icone"],
            "ativa": True
        }
    )

    print("Categoria cadastrada:", categoria.nome)

    for nome_comercio in dados["comercios"]:

        Comercio.objects.update_or_create(
            nome=nome_comercio,
            categoria=categoria,
            defaults={
                "bairro": "Centro",
                "endereco": "Rua Principal, Centro",
                "cidade": "Tianguá",
                "estado": "CE",
                "telefone": "",
                "whatsapp": "",
                "horario_funcionamento": "Segunda a sábado, 08h às 18h",
                "descricao": (
                    "Estabelecimento de demonstração "
                    "do Guia Comercial."
                ),
                "aprovado": True
            }
        )

        print("  Comércio cadastrado:", nome_comercio)


print("\nCadastro concluído!")
print("Total de categorias:", Categoria.objects.count())
print("Total de comércios:", Comercio.objects.count())
