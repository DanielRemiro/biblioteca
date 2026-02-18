from odoo import models, fields, api

class Autor(models.Model):
    _name = 'biblioteca.autor'
    _description = 'Modelo para autores de libros'

    nombre = fields.Char(string='Nombre', required=True)
    nacionalidad = fields.Char(string='Nacionalidad')
    fecha_nacimiento = fields.Date(string='Fecha de Nacimiento')