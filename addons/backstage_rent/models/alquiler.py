from odoo import api, models, fields #Api trae los decoradores: le dicen a Odoo cuando ejecutar un metodo.


class Alquiler(models.Model):
    _name = 'backstage.alquiler'        # Odoo crea en PostgreSQL la tabla backstage_ alquiler
    _description = 'Alquiler de equipo'
    _rec_name = 'equipo_id'

    equipo_id = fields.Many2one('backstage.equipo', string='Equipo', required=True) # Un equipo puede tener muchos alquileres
    cliente_id = fields.Many2one('res.partner', string='Cliente', required=True)    # Un cliente puede tener muchos alquileres
    fecha_inicio = fields.Date(string='Desde', required=True,
                               default=fields.Date.context_today)
    fecha_fin = fields.Date(string='Hasta', required=True)
    estado = fields.Selection([
        ('presupuesto', 'Presupuesto'),
        ('en_curso', 'En curso'),
        ('devuelto', 'Devuelto'),
    ], string='Estado', default='presupuesto')

    # ---- Clase 4: cálculos ----
    precio_dia = fields.Float(related='equipo_id.precio_dia', string='Precio por día')
    # related: un campo relacionado: Muestra en el alquiler el precio del equipo, entrando por el ManyZone equipo_id.
    # Asi, si cambio el precio en el equipo, directamente se cambia en el alquiler.
    dias = fields.Integer(string='Días', compute='_compute_total', store=True)
    # compute: Indica que es un campo calculado(su valor no lo indica nadie a mano, se calcula en un metodo).
    total = fields.Float(string='Total (€)', compute='_compute_total', store=True)
    
    @api.depends('fecha_inicio', 'fecha_fin', 'equipo_id.precio_dia')
    def _compute_total(self):
        for alquiler in self:
            if alquiler.fecha_inicio and alquiler.fecha_fin:
                alquiler.dias = (alquiler.fecha_fin - alquiler.fecha_inicio).days + 1
            else:
                alquiler.dias = 0
            alquiler.total = alquiler.dias * alquiler.equipo_id.precio_dia

    # Este metodo (compute_total) solo se ejecuta cuando existe una fecha de inicio y de fin y un precio por dia del equipo.
    
