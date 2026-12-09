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
    return env['equipo.prestamos.equipo'].search(filtro)    