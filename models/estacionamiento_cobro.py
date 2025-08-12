from odoo import api, fields, models
from odoo.exceptions import ValidationError

class EstacionamientoCobro(models.Model):
    _name = 'estacionamiento.cobro'
    _description = 'Configuración de tarifas de estacionamiento'

    tarifa_hora = fields.Float(string='Precio por hora', required=True)

    tarifa_dia = fields.Float(string='Precio por día', compute='_compute_tarifas', store=True)
    tarifa_semana = fields.Float(string='Precio por semana', compute='_compute_tarifas', store=True)
    tarifa_mes = fields.Float(string='Precio por mes', compute='_compute_tarifas', store=True)
    editable = fields.Boolean(string="¿Habilitar edición?", default=False)

    @api.depends('tarifa_hora')
    def _compute_tarifas(self):
        for valor in self:                                    # iNGRESO SOLO EL VALOR HORA
            valor.tarifa_dia = valor.tarifa_hora * 24 * 0.9   # 10% de descuento
            valor.tarifa_semana = valor.tarifa_dia * 6        # paga solo 6 días
            valor.tarifa_mes = valor.tarifa_dia * 25          # paga solo 25 días

    """ @api.model
    def create(self, vals):
        if self.search_count([]) >= 1:
            raise ValidationError("Ya existe una tarifa configurada. Solo se permite una.")
        return super().create(vals) """