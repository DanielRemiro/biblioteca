from odoo import models, fields, api

class Libro(models.Model):
    _name = 'biblioteca.libro'
    _description = 'Modelo para libros'

    titulo = fields.Char(string='Título', required=True)
    isbn = fields.Char(string='ISBN')
    fecha_publicacion = fields.Date(string='Fecha de Publicación')
    autor_id = fields.Many2one('biblioteca.autor', string='Autor')
    