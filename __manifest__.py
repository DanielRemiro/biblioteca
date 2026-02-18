# -*- coding: utf-8 -*-
{
    'name': "biblioteca",

    'summary': """Ejercicio biblioteca""",

    'description': """
        Segundo ejercicio del curso de Odoo. Se trata de una aplicación para gestionar una biblioteca, con modelos para libros, autores y préstamos.
    """,

    'author': "Daniel Remiro",
    'website': "https://www.iespabloserrano.com",

    'category': 'odoo',
    'version': '0.1',

    'data': [
        'views/biblioteca_views.xml',
        'views/autor_views.xml',
        'views/prestamo_views.xml',
    ]
}