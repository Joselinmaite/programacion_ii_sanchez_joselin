# models/venta.py
from odoo import fields, models


class Venta(models.Model):
    _name = 'equipo.prestamos.venta'
    _description = 'Venta de zapato'
    _order = 'fecha_venta desc, id desc'

    zapato_id = fields.Many2one(
        comodel_name='equipo.prestamos.zapato',
        string='Zapato',
        required=True,
        ondelete='restrict',
        index=True,
    )
    cliente_id = fields.Many2one(
        comodel_name='res.partner',
        string='Cliente',
        required=True,
        ondelete='restrict',
        index=True,
    )
    fecha_venta = fields.Date(
        string='Fecha de venta',
        default=fields.Date.context_today,
        required=True,
    )
    cantidad = fields.Integer(string='Cantidad', default=1, required=True)
    estado = fields.Selection(
        [
            ('pendiente', 'Pendiente'),
            ('pagada', 'Pagada'),
            ('cancelada', 'Cancelada'),
        ],
        string='Estado',
        default='pendiente',
        required=True,
    )
    promocion_ids = fields.Many2many(
        comodel_name='equipo.prestamos.promocion',
        relation='equipo_prestamos_venta_promocion_rel',
        column1='venta_id',
        column2='promocion_id',
        string='Promociones',
    )
