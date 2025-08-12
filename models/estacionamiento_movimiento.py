from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError
from datetime import timedelta

class EstacionamientoMovimiento(models.Model):
    _name = 'estacionamiento.movimiento'
    _description = 'Movimiento de entrada y salida de vehículos'

    vehiculo_id = fields.Many2one('estacionamiento.vehiculo', string='Vehículo', required=True)
    lugar_id = fields.Many2one('estacionamiento.lugar', string='Plaza', required=True)
    hora_entrada = fields.Datetime(string='Hora de entrada', default=fields.Datetime.now, required=True)
    hora_salida = fields.Datetime(string='Hora de salida')
    total_a_pagar = fields.Float(string='Total a pagar', compute='_compute_total_a_pagar', store=True)
    tiempo_total = fields.Char(string='Tiempo total', compute='_compute_tiempo_total', store=True)

    estado = fields.Selection([
        ('ingresado', 'Ingresado'),
        ('retirado', 'Retirado')
    ], string='Estado', default='ingresado', required=True)

    show_hora_entrada = fields.Boolean(compute='_compute_field_visibility', store=True)
    show_hora_salida = fields.Boolean(compute='_compute_field_visibility', store=True)

    @api.depends('estado')
    def _compute_field_visibility(self):
        for rec in self:
            rec.show_hora_entrada = rec.estado != 'retirado'
            rec.show_hora_salida = rec.estado != 'ingresado'

    @api.model
    def create(self, vals):
        if vals.get('estado', 'ingresado') == 'ingresado':
            lugar = self.env['estacionamiento.lugar'].browse(vals['lugar_id'])
            if lugar.ocupado:
                raise ValidationError("Esta plaza ya está ocupada.")

            vehiculo_id = vals.get('vehiculo_id')
            if vehiculo_id:
                existe = self.search([
                    ('vehiculo_id', '=', vehiculo_id),
                    ('estado', '=', 'ingresado')
                ])
                if existe:
                    raise ValidationError("Este vehículo ya está estacionado.")

            lugar.ocupado = True

        return super().create(vals)

    def write(self, vals):
        for rec in self:
            estado_anterior = rec.estado
            estado_nuevo = vals.get('estado', rec.estado)

            if estado_anterior == 'ingresado' and estado_nuevo == 'retirado':
                rec.lugar_id.ocupado = False

        return super().write(vals)

    @api.depends('hora_entrada', 'hora_salida')
    def _compute_total_a_pagar(self):
        tarifa = self.env['estacionamiento.cobro'].search([], limit=1)
        for mov in self:
            if mov.hora_entrada and mov.hora_salida and tarifa:
                tiempo = mov.hora_salida - mov.hora_entrada
                horas = tiempo.total_seconds() / 3600.0
                mov.total_a_pagar = round(horas * tarifa.tarifa_hora, 2)
            else:
                mov.total_a_pagar = 0.0

    @api.depends('hora_entrada', 'hora_salida')
    def _compute_tiempo_total(self):
        for mov in self:
            if mov.hora_entrada and mov.hora_salida:
                duracion = mov.hora_salida - mov.hora_entrada
                total_minutos = int(duracion.total_seconds() // 60)
                horas = total_minutos // 60
                minutos = total_minutos % 60
                mov.tiempo_total = f"{horas} horas, {minutos} minutos"
            else:
                mov.tiempo_total = ""

    def marcar_salida(self):
        for mov in self:
            if mov.estado == 'retirado':
                raise UserError("Este vehículo ya fue retirado.")
            if not mov.lugar_id:
                raise UserError("Este movimiento no tiene plaza asignada.")

            hora_salida = fields.Datetime.now()

            tarifa = self.env['estacionamiento.cobro'].search([], limit=1)
            total = 0.0
            if tarifa:
                tiempo = hora_salida - mov.hora_entrada
                horas = tiempo.total_seconds() / 3600.0
                total = round(horas * tarifa.tarifa_hora, 2)

            # Actualizar el registro existente
            mov.write({
                'hora_salida': hora_salida,
                'estado': 'retirado',
                'total_a_pagar': total,
            })

            # Liberar el lugar
            mov.lugar_id.write({'ocupado': False})
            mov.lugar_id.invalidate_cache(['vehiculo_actual_id'])
            

            raise UserError(f"Pago: ${total:.2f}\nVehículo retirado con éxito.")

    @api.onchange('vehiculo_id')
    def _onchange_vehiculo_id(self):
        if self.vehiculo_id:
            mov = self.search([
                ('vehiculo_id', '=', self.vehiculo_id.id),
                ('estado', '=', 'ingresado')
            ], limit=1)
            if mov:
                self.lugar_id = mov.lugar_id.id
                self.estado = mov.estado
                self.hora_entrada = mov.hora_entrada
