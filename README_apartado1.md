## Apartado 1 · Mi módulo `backstage_rent`

> Pega esto debajo del Apartado 0 en tu `README.md`. Sustituye lo que está en *cursiva* y borra las líneas que empiezan por `>`. Escribe con tus palabras.

### 1. Modelos y campos

#### `backstage.equipo`

| Campo | Tipo | Para qué sirve |
|---|---|---|
| `name` | `Char` | Nombre del equipo |
| `categoria` | `Selection` | Categoría del equipo |
| `precio_dia` | `Float` | Precio por día del equipo |
| `estado` | `Selection` | Estado del equipo |
| `imagen` | `Image` | Imagen del equipo |
| `alquiler_ids` | `One2many` | Lista de alquileres del equipo |
| *(los demás campos que tengas)* |  |  |

#### `backstage.alquiler`

| Campo | Tipo | Para qué sirve |
|---|---|---|
| `equipo_id` | `Many2one` | Equipo alquilado |
| `cliente_id` | `Many2one` | Cliente que alquila el equipo |
| `fecha_inicio` y `fecha_fin` | `Date` | Fechas de inicio y fin del alquiler |
| `estado` | `Selection` | Estado del alquiler |
| `dias` y `total` | `Integer` y `Float` | Número de días y total del alquiler |

### 2. Cómo se calcula el total

*Dos o tres frases: qué hace `_compute_total`, para qué sirve `@api.depends` y cuándo se vuelve a calcular.*

# _compute_total: sirve para calcular automáticamente los días
# que dura un alquiler y su precio total.

# @api.depends: sirve para indicar a Odoo de qué campos
# depende el cálculo.

# El total se vuelve a calcular cuando se modifica la fecha
# de inicio, la fecha de fin o el precio diario del equipo.

```python
@api.depends('fecha_inicio', 'fecha_fin', 'equipo_id.precio_dia')
def _compute_total(self):
    for alquiler in self:
        if alquiler.fecha_inicio and alquiler.fecha_fin:
            alquiler.dias = (alquiler.fecha_fin - alquiler.fecha_inicio).days + 1
        else:
            alquiler.dias = 0
        alquiler.total = alquiler.dias * alquiler.equipo_id.precio_dia
```

### 3. Consultas con `odoo shell`

```python
equipos = env['backstage.equipo']
alquileres = env['backstage.alquiler']

# Consulta 1: equipos que cuestan más de 30 euros al día.
equipos.search([('precio_dia', '>', 30)]).mapped('name')
# Resultado: ['Sony FX3', 'Canon R6', 'Panel LED Aputure', 'DJI Mavic 3']

# Consulta 2: número de alquileres que duran más de 3 días.
alquileres.search_count([('dias', '>', 3)])
# Resultado: 2 alquileres.

# Consulta 3: suma del total de los alquileres en curso.
sum(alquileres.search([('estado', '=', 'en_curso')]).mapped('total'))
# Resultado: 280.0 euros.
```

### 4. Capturas

![Catálogo de equipos](docs/catalogo.png)

![Formulario de un alquiler con su total](docs/alquiler.png)
