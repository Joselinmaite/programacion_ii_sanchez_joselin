

Zapato = env['equipo.prestamos.zapato']
Venta = env['equipo.prestamos.venta']
Promocion = env['equipo.prestamos.promocion']

zapatos = Zapato.search([])
ventas = Venta.search([])
promociones = Promocion.search([])

# Ver datos
len(zapatos)                             
zapatos.mapped('name')                    
zapatos.mapped('precio')                  
ventas.mapped('zapato_id.name')           
ventas.mapped('cliente_id.name')          
promociones.mapped('name')                

# Buscar un registro puntual
nb = Zapato.search([('codigo', '=', 'B01')])
nb.name                                  



# Uno a muchos
nb.venta_ids                             
Zapato.search([('codigo', '=', 'N01')]).venta_ids    

# Muchos a muchos
venta = ventas[0]
black = Promocion.search([('name', '=', 'Black Friday')])
venta.promocion_ids = [(4, black.id)]     
venta.promocion_ids.mapped('name')                                  




# Consulta de grupos de usuarios
env.ref('base.group_user')

# Consulta de contexto
env.context

# sudo - privilegios elevados
env['equipo.prestamos.venta'].sudo().search_count([])     


#Consultas
Zapato.search([('precio', '>=', 70)])                              
Zapato.search([('precio', '>=', 70), ('name', '=', 'Puma')])       
Zapato.search([], order='name desc', limit=2, offset=0)            

zapatos = Zapato.search([])
for zapato in zapatos:
    print("Zapato nombre:", zapato.name)
    print("Zapato codigo: ", zapato.codigo)
# Zapato nombre: Nike Air
# Zapato codigo:  N01
# Zapato nombre: New Balance
# Zapato codigo:  B01
# Zapato nombre: Puma
# Zapato codigo:  P01

# Contar registros
Venta.search_count([('estado', '=', 'pendiente')])    
Venta.search_count([('estado', '=', 'pagada')])       
Venta.search_count([('estado', '=', 'cancelada')])    


# Dominios de rango

Venta.search([('estado', '=', 'pendiente')])
Venta.search([('estado', '!=', 'pendiente')])
Venta.search([('estado', 'in', ['pendiente', 'pagada'])])

Zapato.search([('codigo', '!=', 'N01')])                 
Zapato.search([('codigo', 'in', ['N01', 'P01'])])        

# Comparaciones con id 
cantidad = Zapato.search_count([('id', '>=', 3)])
cantidad = Zapato.search_count([('id', '>', 3)])
cantidad = Zapato.search_count([('id', '<=', 3)])
cantidad = Zapato.search_count([('id', '<', 3)])


# Operador OR 
Zapato.search(['|', ('precio', '<', 70), ('codigo', '=', 'B01')])   
Zapato.search(['|', ('precio', '>', 90), ('codigo', '=', 'P01')])   

# AND implicito 
Zapato.search([('precio', '>=', 70), '|', ('codigo', '=', 'N01'), ('codigo', '=', 'P01')])   

# Dominios que cruzan relaciones 
Venta.search([('zapato_id.name', '=', 'New Balance')])
Venta.search([('promocion_ids.name', '=', 'Black Friday')])   


# Funcion con filtros opcionales

def buscar_zapatos(precio_min=None, codigo=None):
    filtro = []
    if precio_min:
        filtro.append(('precio', '>=', precio_min))
    if codigo:
        filtro.append(('codigo', '=', codigo))
    return env['equipo.prestamos.zapato'].search(filtro)

buscar_zapatos()                              
buscar_zapatos(precio_min=70)                 
buscar_zapatos(precio_min=70, codigo='P01')   