from odoo import api, fields, models

class EstacionamientoCliente(models.Model):
    _name = 'estacionamiento.cliente'
    _description = 'Cliente del estacionamiento'
    
    nombre = fields.Char('Nombre', required=True)
    dni = fields.Char('Dni', required=True)
    tel = fields.Char('Tel', required=True)
    correo = fields.Char('Correo', required=True)
    vehiculoId = fields.One2many('estacionamiento.vehiculo', 'clienteId', string='Vehiculo')
    
    def _compute_display_name(self):
        for obj in self:
            obj.display_name = obj.nombre