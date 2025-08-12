from odoo import api, fields, models

class EstacionamientoVehiculo(models.Model):
    _name = 'estacionamiento.vehiculo'
    _description = 'Vehículo del cliente'

    patente = fields.Char(string='Patente', required=True)
    marca = fields.Char(string='Marca')
    modelo = fields.Char(string='Modelo', required=True)
    clienteId = fields.Many2one('estacionamiento.cliente', string='Cliente', required=True)

    def _compute_display_name(self):
        for obj in self:
            obj.display_name = obj.patente
