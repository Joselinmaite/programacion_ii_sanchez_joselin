from odoo import fields, models


class Promocion(models.Model):
    _name = 'equipo.prestamos.promocion'
    _description = 'Promoción'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de Promoción')
    descripcion = fields.Char(string='Descripción')
