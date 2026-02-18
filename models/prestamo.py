from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Prestamo(models.Model):
    _name = 'biblioteca.prestamo'
    _description = 'Modelo para prestamos de libros'

    libro_id = fields.Many2one('biblioteca.libro', string='Libro', required=True)
    nombre_del_lector = fields.Char(string='Nombre del Lector', required=True)
    fecha_prestamo = fields.Date(string='Fecha de Préstamo', required=True)
    fecha_devolucion = fields.Date(string='Fecha de Devolución')
    dias_prestamo = fields.Integer(string='Días de Préstamo', compute='_compute_dias_prestamo', store=True)
    devuelto = fields.Boolean(string='Devuelto', store=True,default=False)

    @api.constrains('fecha_devolucion')
    def _check_fecha_devolucion(self):
        for record in self:
            if record.fecha_devolucion and record.fecha_devolucion < record.fecha_prestamo:
                raise ValidationError('La fecha de devolución no puede ser anterior a la fecha de préstamo.')

    @api.depends('fecha_prestamo', 'fecha_devolucion')
    def _compute_dias_prestamo(self):
        for record in self:
            if record.fecha_prestamo and record.fecha_devolucion:
                record.dias_prestamo = (record.fecha_devolucion - record.fecha_prestamo).days
            else:
                record.dias_prestamo = 0

 