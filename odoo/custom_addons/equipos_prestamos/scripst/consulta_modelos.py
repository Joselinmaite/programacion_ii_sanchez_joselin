#Instancia de modelo
Etiqueta=env['equipo.prestamos.etiqueta']
Equipo=env['equipo.prestamos.equipo']
#Recuperar datos de la base de datos
etiquetas= Etiqueta.search([])
equipos= Equipo.search([])
#Imprimir ids
etiquetas
etiquetas.ids

# Ver vista de un campo especifico
etiquetas.mapped('name')


#Tamaño de un arreglo de modelos
len(arreglo)
len(etiquetas)

#Filtrar datos de la base de datos
equipos.filtered(lambda  e: e.estado == 'disponible')

#Ordenar datos
equipos.sorted('name', reverse=True)

#borrar cache de shell
env.cr.rollback()
env.invalidate_all() # luego volver a montar los modelos y consultar en base de datos

# Crear conjuntos
a = Equipo.browse([1,2,3])
b = Equipo.browse([2,3,4])
# Union
a|b
# Interseccion 
a & b
#Resta 
a - b

# Recorrer un recordset
Equipo=env['equipo.prestamos.equipo']
equipos= Equipo.search([])
for equipo in equipos:
    print('Nombre del equipo: ' + equipo.name)
    if (equipo.marca_id):
            print("marca: " +equipo.marca_id.name)


for prestamo in env['equipo.prestamos.prestamo'].browse(self.ids):
    print('prestamo equipo' + prestamo.equipo_id.name)

#Ver el usuario conectado
env.user.name

#Consulta de grupos de usuarios
env.ref('base.group_user')
#Consulta de contexto
env.context

# sudo - privilegios elevados
env['equipo.prestamos.prestamo'].sudo().search_count([])

#Consultas
Equipo.search([('estado' , '=','disponible')])
Equipo.search([('estado' , '=','disponible'), ('name' , '=', 'nueva laptop')])
Equipo.search([], order='name desc', limit=2, offset=0)
for equipo in equipos:
    print("Equipo nombre:", equipo.name)
    print("Equipo codigo: ", equipo.codigo)
 
Equipo nombre: MONITOR LG 32 PULGADAS
Equipo codigo:  LG01
Equipo nombre: MONITOR 24
Equipo codigo:  MON24
Equipo nombre: Laptop
Equipo codigo:  ABC
Equipo nombre: IMPRESORA LASER
Equipo codigo:  IMP02
Equipo.search_count([('estado', '=', 'mantenimiento')])
Equipo.search_count([('estado', '=', 'disponible')])
#Dominios de rango
Equipo.search([('estado', '=', 'disponible')])
Equipo.search([('estado', '!=', 'disponible')])
Equipo.search([('estado', 'in', ['disponible', 'mantenimiento'])])



equipos= Equipo.search_count([('id', '>=',3)])
equipos= Equipo.search_count([('id', '>',3)])
equipos= Equipo.search_count([('id', '<=',3)])
equipos= Equipo.search_count([('id', '<',3)])

equipos= Equipo.search(['|',('estado','=', 'disponible'),('categoria','=','impresora')])
equipos= Equipo.search(['|',('estado','=', 'disponible'),('categoria','=','proyetor')])

equipos= Equipo.search([('estado','=', 'disponible'),'|',('estado','=', 'disponible'),('categoria','=','impresora')])


def dominio_equipos(categoria=None, solo_disponibles=False):
    filtro=[]
    if categoria:
        filtro.append(('estado','=', 'impresora'))
    if solo_disponibles:
         filtro.append(('estado','=', 'disponible'))
 FEATURE-2026-2-10-ODOO-SHELL
    return env['equipo.prestamos.equipo'].search(filtro)    


Etiqueta=env['equipo.prestamos.etiqueta']
Etiqueta.create([{'name':'Equipo de oficina ', 'codigo':'eq011', 'descripcion':'descripcion equipos de oficina'},{'name':'Mesas de oficina', 'codigo': 'mesas', 'descripcion':'mesas para la UTE'}])

env.cr.commit()

etiqueta=Etiqueta.browse(5)
etiqueta.write({'name':'mesas de oficina updated'})

#Actualizacion
Equipo.search([('categoria','=','otro')]).write({'estado':'mantenimiento'})

equipo= Equipo.browse(1)
equipo.write({'name':'laptop ABC'})

Promocion.search([('name','=','Navideña')]).write({'name':'Fin de año'})


Etiqueta.create({
     'name':'Monitor SAMNSUMG 55 PULGADAS', 
     'codigo':'mon021',
     'categoria':'otro',
     'prestamos_ids':[
          Command.create({'solicitante_id': 1'fecha_prestamo':'2026-12-01'}),
        Command.create({'solicitante_id': 2 'fecha_prestamo':'2026-12-12'}),
     ]
    }
)

#borrar registros
etiqueta_para_eliminar=Etiqueta.browse(8)

etiqueta_para_eliminar.unlink()
#BUscar registros
Equipo.search_read([('estado', '=', 'disponible')],['name','codigo'])
Etiqueta.browse(6).exists()

env['equipo.prestamos.prestamo']._read_group(
    domain=[],
    groupby=['estado'],
    aggregates=['id:count'],
     
)

    return env['equipo.prestamos.equipo'].search(filtro)    
main
