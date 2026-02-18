from odoo import models, fields, api

class Prestamo(models.Model):
    _name = 'biblioteca.prestamo'
    _description = 'Modelo para prestamos de libros'

    libro_id = fields.Many2one('biblioteca.libro', string='Libro', required=True)
    nombre_del_lector = fields.Char(string='Nombre del Lector', required=True)
    fecha_prestamo = fields.Date(string='Fecha de Préstamo', required=True)
    fecha_devolucion = fields.Date(string='Fecha de Devolución')