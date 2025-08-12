from odoo import models, fields, api
from odoo.exceptions import ValidationError

class EstacionamientoLugar(models.Model):
    _name = 'estacionamiento.lugar'
    _description = 'Lugar de estacionamiento'
    _order = 'nombre'

    nombre = fields.Char(string='Nombre', required=True)
    ocupado = fields.Boolean(string='Ocupado', default=False)
    vehiculo_actual_id = fields.Many2one('estacionamiento.vehiculo', string='Vehículo actual', compute='_compute_vehiculo_actual', store=True, readonly=True)


    _sql_constraints = [
        ('nombre_unico', 'unique(nombre)', 'El nombre de la plaza debe ser único.'),
    ]

    @api.model
    def create(self, vals):
        if self.search_count([]) >= 10:
            raise ValidationError("No se pueden crear más de 10 plazas de estacionamiento.")
        return super().create(vals)
    
    @api.depends('ocupado')
    def _compute_vehiculo_actual(self):
        for lugar in self:
            if lugar.ocupado:
                movimiento = self.env['estacionamiento.movimiento'].search([
                    ('lugar_id', '=', lugar.id),
                    ('estado', '=', 'ingresado')
                ], limit=1, order="hora_entrada desc")
                lugar.vehiculo_actual_id = movimiento.vehiculo_id if movimiento else False
            else:
                lugar.vehiculo_actual_id = False