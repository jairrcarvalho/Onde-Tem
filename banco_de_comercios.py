
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from comercios.models import Categoria, Comercio


# =====================================
# 1. CATEGORIAS
# =====================================

categorias = [
    ("Mercados e Mercearias", "🛒"),
    ("Padarias e Confeitarias", "🥖"),
    ("Restaurantes e Lanchonetes", "🍔"),
    ("Farmácias", "💊"),
    ("Salões de Beleza", "💇"),
    ("Oficinas Mecânicas", "🔧"),
    ("Lojas de Roupas", "👕"),
    ("Materiais de Construção", "🧱"),
    ("Informática e Tecnologia", "💻"),
    ("Serviços Gerais", "🛠️"),
]


# =====================================
# 2. COMÉRCIOS
# =====================================

comercios = [

    # MERCADOS E MERCEARIAS

    {
        "categoria": "Mercados e Mercearias",
        "nome": "Mercadinho Central",
        "descricao": "Mercadinho com grande variedade de alimentos, bebidas, produtos de limpeza, higiene pessoal e itens essenciais para o dia a dia. Atendimento familiar e ambiente organizado.",
        "endereco": "Rua Coronel Joaquim, 120",
        "bairro": "Centro",
        "telefone": "(88) 99000-0001",
        "whatsapp": "(88) 99000-0001",
        "horario": "Segunda a sábado: 07h às 20h. Domingo: 07h às 12h."
    },

    {
        "categoria": "Mercados e Mercearias",
        "nome": "Supermercado Econômico",
        "descricao": "Supermercado com variedade de produtos alimentícios, hortifruti, bebidas, produtos de limpeza e ofertas semanais para seus clientes.",
        "endereco": "Avenida Prefeito Jaques Nunes, 250",
        "bairro": "Centro",
        "telefone": "(88) 99000-0002",
        "whatsapp": "(88) 99000-0002",
        "horario": "Segunda a sábado: 07h às 21h. Domingo: 07h às 13h."
    },

    {
        "categoria": "Mercados e Mercearias",
        "nome": "Mercearia São José",
        "descricao": "Mercearia de bairro que oferece alimentos básicos, bebidas, produtos de higiene e limpeza, com atendimento próximo e variedade de produtos.",
        "endereco": "Rua da Independência, 85",
        "bairro": "Tianguazinho",
        "telefone": "(88) 99000-0003",
        "whatsapp": "(88) 99000-0003",
        "horario": "Segunda a sábado: 07h às 19h."
    },


    # PADARIAS E CONFEITARIAS

    {
        "categoria": "Padarias e Confeitarias",
        "nome": "Padaria Pão Quente",
        "descricao": "Padaria especializada na produção de pães fresquinhos, bolos, salgados, biscoitos e opções variadas para o café da manhã e lanche da tarde.",
        "endereco": "Rua Maestro Quincas Bezerril, 45",
        "bairro": "Centro",
        "telefone": "(88) 99000-0004",
        "whatsapp": "(88) 99000-0004",
        "horario": "Todos os dias: 05h30 às 19h."
    },

    {
        "categoria": "Padarias e Confeitarias",
        "nome": "Delícias da Serra",
        "descricao": "Confeitaria especializada em bolos personalizados, tortas, doces, sobremesas e encomendas para aniversários, casamentos e eventos especiais.",
        "endereco": "Rua Deputado Manoel Francisco, 180",
        "bairro": "Centro",
        "telefone": "(88) 99000-0005",
        "whatsapp": "(88) 99000-0005",
        "horario": "Segunda a sábado: 08h às 19h."
    },

    {
        "categoria": "Padarias e Confeitarias",
        "nome": "Panificadora Bom Sabor",
        "descricao": "Panificadora com produção diária de pães, bolos, biscoitos, salgados e lanches variados, ideal para o café da manhã e da tarde.",
        "endereco": "Avenida Moisés Moita, 320",
        "bairro": "Frecheiras",
        "telefone": "(88) 99000-0006",
        "whatsapp": "(88) 99000-0006",
        "horario": "Todos os dias: 06h às 20h."
    },


    # RESTAURANTES E LANCHONETES

    {
        "categoria": "Restaurantes e Lanchonetes",
        "nome": "Restaurante Sabor Caseiro",
        "descricao": "Restaurante com refeições caseiras, pratos executivos, carnes, acompanhamentos e opções variadas para o almoço, com ambiente familiar.",
        "endereco": "Rua Prefeito Gonçalo Vieira, 90",
        "bairro": "Centro",
        "telefone": "(88) 99000-0007",
        "whatsapp": "(88) 99000-0007",
        "horario": "Segunda a sábado: 10h30 às 14h30."
    },

    {
        "categoria": "Restaurantes e Lanchonetes",
        "nome": "Lanchonete Ponto do Sabor",
        "descricao": "Lanchonete especializada em hambúrgueres, sanduíches, batatas fritas, sucos naturais, refrigerantes e lanches preparados na hora.",
        "endereco": "Rua Capitão Joaquim Lourenço, 150",
        "bairro": "Centro",
        "telefone": "(88) 99000-0008",
        "whatsapp": "(88) 99000-0008",
        "horario": "Terça a domingo: 17h às 23h."
    },

    {
        "categoria": "Restaurantes e Lanchonetes",
        "nome": "Churrascaria da Serra",
        "descricao": "Estabelecimento especializado em churrasco, carnes assadas, acompanhamentos, refeições completas e opções para encontros em família.",
        "endereco": "Avenida Enfermeiro José Evangelista, 210",
        "bairro": "Centro",
        "telefone": "(88) 99000-0009",
        "whatsapp": "(88) 99000-0009",
        "horario": "Terça a domingo: 11h às 15h e 18h às 22h."
    },


    # FARMÁCIAS

    {
        "categoria": "Farmácias",
        "nome": "Farmácia Saúde Total",
        "descricao": "Farmácia com medicamentos, produtos de higiene pessoal, perfumaria, vitaminas e itens para cuidados com a saúde e bem-estar.",
        "endereco": "Rua Coronel Joaquim, 200",
        "bairro": "Centro",
        "telefone": "(88) 99000-0010",
        "whatsapp": "(88) 99000-0010",
        "horario": "Segunda a sábado: 07h às 21h."
    },

    {
        "categoria": "Farmácias",
        "nome": "Drogaria Bem Estar",
        "descricao": "Drogaria com variedade de medicamentos, produtos farmacêuticos, higiene, perfumaria e atendimento para orientação sobre produtos.",
        "endereco": "Avenida Prefeito Jaques Nunes, 400",
        "bairro": "Centro",
        "telefone": "(88) 99000-0011",
        "whatsapp": "(88) 99000-0011",
        "horario": "Segunda a sábado: 08h às 20h. Domingo: 08h às 12h."
    },

    {
        "categoria": "Farmácias",
        "nome": "Farmácia Popular",
        "descricao": "Estabelecimento farmacêutico com medicamentos e produtos voltados aos cuidados pessoais, saúde e bem-estar da população.",
        "endereco": "Rua da Independência, 130",
        "bairro": "Tianguazinho",
        "telefone": "(88) 99000-0012",
        "whatsapp": "(88) 99000-0012",
        "horario": "Segunda a sábado: 07h às 19h."
    },


    # SALÕES DE BELEZA

    {
        "categoria": "Salões de Beleza",
        "nome": "Studio Beleza & Cia",
        "descricao": "Espaço de beleza que oferece cortes, escovas, hidratação, coloração e tratamentos capilares, com atendimento personalizado.",
        "endereco": "Rua Maestro Quincas Bezerril, 100",
        "bairro": "Centro",
        "telefone": "(88) 99000-0013",
        "whatsapp": "(88) 99000-0013",
        "horario": "Terça a sábado: 08h às 18h."
    },

    {
        "categoria": "Salões de Beleza",
        "nome": "Espaço Bella",
        "descricao": "Salão de beleza especializado em penteados, manicure, pedicure, escovas, tratamentos capilares e cuidados estéticos.",
        "endereco": "Rua Deputado Manoel Francisco, 220",
        "bairro": "Centro",
        "telefone": "(88) 99000-0014",
        "whatsapp": "(88) 99000-0014",
        "horario": "Segunda a sábado: 08h às 19h."
    },

    {
        "categoria": "Salões de Beleza",
        "nome": "Barbearia Estilo",
        "descricao": "Barbearia com cortes masculinos, degradê, acabamento, desenho de barba e cuidados pessoais em ambiente confortável.",
        "endereco": "Avenida Moisés Moita, 350",
        "bairro": "Frecheiras",
        "telefone": "(88) 99000-0015",
        "whatsapp": "(88) 99000-0015",
        "horario": "Terça a sábado: 08h às 20h."
    },


    # OFICINAS MECÂNICAS

    {
        "categoria": "Oficinas Mecânicas",
        "nome": "Oficina Motor Forte",
        "descricao": "Oficina automotiva com serviços de manutenção preventiva, revisão, troca de óleo, diagnóstico e reparos mecânicos em veículos.",
        "endereco": "Rua Capitão Joaquim Lourenço, 300",
        "bairro": "Centro",
        "telefone": "(88) 99000-0016",
        "whatsapp": "(88) 99000-0016",
        "horario": "Segunda a sexta: 08h às 18h. Sábado: 08h às 12h."
    },

    {
        "categoria": "Oficinas Mecânicas",
        "nome": "Moto Center",
        "descricao": "Oficina especializada em motocicletas, oferecendo revisão, manutenção, troca de peças, troca de óleo e reparos em geral.",
        "endereco": "Avenida Enfermeiro José Evangelista, 180",
        "bairro": "Centro",
        "telefone": "(88) 99000-0017",
        "whatsapp": "(88) 99000-0017",
        "horario": "Segunda a sábado: 08h às 18h."
    },

    {
        "categoria": "Oficinas Mecânicas",
        "nome": "Auto Mecânica São Paulo",
        "descricao": "Oficina de mecânica geral com serviços de suspensão, freios, manutenção preventiva e revisão de automóveis.",
        "endereco": "Rua da Independência, 250",
        "bairro": "Tianguazinho",
        "telefone": "(88) 99000-0018",
        "whatsapp": "(88) 99000-0018",
        "horario": "Segunda a sexta: 07h30 às 17h30."
    },


    # LOJAS DE ROUPAS

    {
        "categoria": "Lojas de Roupas",
        "nome": "Moda Popular",
        "descricao": "Loja de roupas masculinas, femininas e infantis, com peças casuais, opções para o trabalho e diferentes ocasiões.",
        "endereco": "Rua Coronel Joaquim, 350",
        "bairro": "Centro",
        "telefone": "(88) 99000-0019",
        "whatsapp": "(88) 99000-0019",
        "horario": "Segunda a sexta: 08h às 18h. Sábado: 08h às 13h."
    },

    {
        "categoria": "Lojas de Roupas",
        "nome": "Estilo Fashion",
        "descricao": "Loja de moda casual com roupas, bolsas, acessórios e peças selecionadas para quem procura estilo e praticidade.",
        "endereco": "Avenida Prefeito Jaques Nunes, 500",
        "bairro": "Centro",
        "telefone": "(88) 99000-0020",
        "whatsapp": "(88) 99000-0020",
        "horario": "Segunda a sábado: 08h às 18h."
    },

    {
        "categoria": "Lojas de Roupas",
        "nome": "Boutique Elegance",
        "descricao": "Boutique especializada em moda feminina, vestidos, acessórios e peças para eventos e ocasiões especiais.",
        "endereco": "Rua Maestro Quincas Bezerril, 160",
        "bairro": "Centro",
        "telefone": "(88) 99000-0021",
        "whatsapp": "(88) 99000-0021",
        "horario": "Segunda a sábado: 09h às 18h."
    },


    # MATERIAIS DE CONSTRUÇÃO

    {
        "categoria": "Materiais de Construção",
        "nome": "ConstruLar",
        "descricao": "Loja de materiais de construção com ferramentas, tintas, produtos hidráulicos, elétricos e itens para reformas.",
        "endereco": "Avenida Moisés Moita, 450",
        "bairro": "Frecheiras",
        "telefone": "(88) 99000-0022",
        "whatsapp": "(88) 99000-0022",
        "horario": "Segunda a sexta: 07h às 17h30. Sábado: 07h às 12h."
    },

    {
        "categoria": "Materiais de Construção",
        "nome": "Depósito São João",
        "descricao": "Depósito de materiais para construção com cimento, areia, tijolos, brita e produtos para obras residenciais e comerciais.",
        "endereco": "Rua Deputado Manoel Francisco, 300",
        "bairro": "Centro",
        "telefone": "(88) 99000-0023",
        "whatsapp": "(88) 99000-0023",
        "horario": "Segunda a sábado: 07h às 17h."
    },

    {
        "categoria": "Materiais de Construção",
        "nome": "Casa do Construtor",
        "descricao": "Comércio de ferramentas, equipamentos, materiais de construção e produtos para manutenção e reforma de imóveis.",
        "endereco": "Rua Capitão Joaquim Lourenço, 400",
        "bairro": "Centro",
        "telefone": "(88) 99000-0024",
        "whatsapp": "(88) 99000-0024",
        "horario": "Segunda a sexta: 07h às 18h. Sábado: 07h às 12h."
    },


    # INFORMÁTICA E TECNOLOGIA

    {
        "categoria": "Informática e Tecnologia",
        "nome": "Tech Informática",
        "descricao": "Loja de informática com computadores, notebooks, periféricos, acessórios, equipamentos e serviços de manutenção técnica.",
        "endereco": "Rua Coronel Joaquim, 450",
        "bairro": "Centro",
        "telefone": "(88) 99000-0025",
        "whatsapp": "(88) 99000-0025",
        "horario": "Segunda a sexta: 08h às 18h. Sábado: 08h às 12h."
    },

    {
        "categoria": "Informática e Tecnologia",
        "nome": "Mundo Digital",
        "descricao": "Loja de acessórios para celulares, carregadores, fones de ouvido, capas, películas e equipamentos eletrônicos.",
        "endereco": "Avenida Prefeito Jaques Nunes, 600",
        "bairro": "Centro",
        "telefone": "(88) 99000-0026",
        "whatsapp": "(88) 99000-0026",
        "horario": "Segunda a sábado: 08h às 18h."
    },

    {
        "categoria": "Informática e Tecnologia",
        "nome": "Conecta Tecnologia",
        "descricao": "Assistência técnica especializada em computadores, notebooks e celulares, oferecendo manutenção, suporte e instalação de sistemas.",
        "endereco": "Rua da Independência, 320",
        "bairro": "Tianguazinho",
        "telefone": "(88) 99000-0027",
        "whatsapp": "(88) 99000-0027",
        "horario": "Segunda a sexta: 08h às 18h."
    },


    # SERVIÇOS GERAIS

    {
        "categoria": "Serviços Gerais",
        "nome": "Refrigeração Serra",
        "descricao": "Serviços de instalação, limpeza e manutenção de ar-condicionado, geladeiras e equipamentos de refrigeração residencial e comercial.",
        "endereco": "Rua Maestro Quincas Bezerril, 250",
        "bairro": "Centro",
        "telefone": "(88) 99000-0028",
        "whatsapp": "(88) 99000-0028",
        "horario": "Segunda a sábado: 08h às 17h."
    },

    {
        "categoria": "Serviços Gerais",
        "nome": "Elétrica Segura",
        "descricao": "Prestação de serviços elétricos residenciais e comerciais, incluindo instalações, manutenção, reparos e troca de componentes.",
        "endereco": "Avenida Moisés Moita, 500",
        "bairro": "Frecheiras",
        "telefone": "(88) 99000-0029",
        "whatsapp": "(88) 99000-0029",
        "horario": "Segunda a sábado: 08h às 18h."
    },

    {
        "categoria": "Serviços Gerais",
        "nome": "Hidráulica Express",
        "descricao": "Serviços hidráulicos, instalação de torneiras, reparos de vazamentos, manutenção de encanamentos e instalações residenciais.",
        "endereco": "Rua Deputado Manoel Francisco, 350",
        "bairro": "Centro",
        "telefone": "(88) 99000-0030",
        "whatsapp": "(88) 99000-0030",
        "horario": "Segunda a sexta: 08h às 17h."
    },
]


# =====================================
# 3. CADASTRAR CATEGORIAS
# =====================================

categorias_objetos = {}

for nome, icone in categorias:

    categoria, criado = Categoria.objects.update_or_create(
        nome=nome,
        defaults={
            "icone": icone,
            "ativa": True,
        }
    )

    categorias_objetos[nome] = categoria


# =====================================
# 4. CADASTRAR COMÉRCIOS
# =====================================

for item in comercios:

    categoria = categorias_objetos[item["categoria"]]

    Comercio.objects.update_or_create(
        nome=item["nome"],
        defaults={
            "categoria": categoria,
            "descricao": item["descricao"],
            "endereco": item["endereco"],
            "bairro": item["bairro"],
            "telefone": item["telefone"],
            "whatsapp": item["whatsapp"],
            "horario_funcionamento": item["horario"],
            "imagem": None,
            "latitude": None,
            "longitude": None,
            "cidade": "Tianguá",
            "estado": "CE",
            "aprovado": True,
            "destaque": False,
        }
    )


# =====================================
# 5. CONFERÊNCIA
# =====================================

print("\n========== CADASTRO CONCLUÍDO ==========")

print("Categorias utilizadas:", len(categorias_objetos))
print("Comércios processados:", len(comercios))
print("Total de categorias no banco:", Categoria.objects.count())
print("Total de comércios no banco:", Comercio.objects.count())

print("\nDISTRIBUIÇÃO POR CATEGORIA:")

for categoria in categorias_objetos.values():

    quantidade = categoria.comercios.count()

    print(f"{categoria.nome}: {quantidade} comércio(s)")

    if quantidade < 1:
        print("ATENÇÃO: Categoria sem comércio!")

print("\n========================================")
