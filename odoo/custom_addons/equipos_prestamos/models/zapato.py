from odoo import fields, models


class Zapato(models.Model):
    _name = 'equipo.prestamos.zapato'
    _description = 'Zapato'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código')
    precio = fields.Float(string='Precio')
    stock = fields.Integer(string='Stock')
    venta_ids = fields.One2many(
        comodel_name='equipo.prestamos.venta',
        inverse_name='zapato_id',
        string='Historial de ventas',
    )
 