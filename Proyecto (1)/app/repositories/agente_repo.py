# -- 1. Obtener todos los agentes
# CREATE PROCEDURE sp_ObtenerAgentes
# AS
# BEGIN
#     SELECT * FROM dbo.Agentes ORDER BY nombre_completo;
# END
# GO

# -- 2. Obtener un agente por ID
# CREATE PROCEDURE sp_ObtenerAgentePorID
#     @AgenteID UNIQUEIDENTIFIER
# AS
# BEGIN
#     SELECT * FROM dbo.Agentes WHERE agente_id = @AgenteID;
# END
# GO

# -- 3. Crear nuevo agente
# CREATE PROCEDURE sp_CrearAgente
#     @Nombre VARCHAR(100),
#     @Region VARCHAR(50),
#     @Puesto VARCHAR(50),
#     @Usuario VARCHAR(50),
#     @Contrasena VARCHAR(100),
#     @FechaIngreso DATE,
#     @Estado VARCHAR(20)
# AS
# BEGIN
#     -- NEWID() genera el ID automáticamente
#     INSERT INTO dbo.Agentes (agente_id, nombre_completo, region, puesto, usuario, contrasena, fecha_ingreso, estado)
#     VALUES (NEWID(), @Nombre, @Region, @Puesto, @Usuario, @Contrasena, @FechaIngreso, @Estado);
# END
# GO

# -- 4. Actualizar agente
# CREATE PROCEDURE sp_ActualizarAgente
#     @AgenteID UNIQUEIDENTIFIER,
#     @Nombre VARCHAR(100),
#     @Region VARCHAR(50),
#     @Puesto VARCHAR(50),
#     @Contrasena VARCHAR(100) = NULL, -- Opcional
#     @FechaIngreso DATE,
#     @Estado VARCHAR(20)
# AS
# BEGIN
#     UPDATE dbo.Agentes
#     SET nombre_completo = @Nombre,
#         region = @Region,
#         puesto = @Puesto,
#         -- Solo actualizamos la contraseña si no es NULL (si enviaron una nueva)
#         contrasena = ISNULL(@Contrasena, contrasena), 
#         fecha_ingreso = @FechaIngreso,
#         estado = @Estado
#     WHERE agente_id = @AgenteID;
# END
# GO

# -- 5. Eliminar agente
# CREATE PROCEDURE sp_EliminarAgente
#     @AgenteID UNIQUEIDENTIFIER
# AS
# BEGIN
#     DELETE FROM dbo.Agentes WHERE agente_id = @AgenteID;
# END
# GO


# from app import db
# from sqlalchemy import text

# class AgenteRepository:

#     @staticmethod
#     def get_all():
#         try:
#             # Ejecutar SP
#             sql = text("EXEC sp_ObtenerAgentes")
#             result = db.session.execute(sql)
            
#             # Mapear resultados a lista de diccionarios
#             agentes = []
#             for row in result.mappings():
#                 agentes.append({
#                     'agente_id': row['agente_id'],
#                     'nombre_completo': row['nombre_completo'],
#                     'region': row['region'],
#                     'puesto': row['puesto'],
#                     'usuario': row['usuario'],
#                     'estado': row['estado']
#                     # No devolvemos contraseña por seguridad
#                 })
#             return agentes
#         except Exception as e:
#             print(f"Error get_all: {e}")
#             return []

#     @staticmethod
#     def get_by_id(agente_id):
#         try:
#             sql = text("EXEC sp_ObtenerAgentePorID @AgenteID = :id")
#             result = db.session.execute(sql, {'id': agente_id})
            
#             # Obtener la primera fila
#             row = result.mappings().first()
            
#             if row:
#                 return {
#                     'agente_id': row['agente_id'],
#                     'nombre_completo': row['nombre_completo'],
#                     'region': row['region'],
#                     'puesto': row['puesto'],
#                     'usuario': row['usuario'],
#                     'fecha_ingreso': row['fecha_ingreso'],
#                     'estado': row['estado']
#                 }
#             return None
#         except Exception as e:
#             print(f"Error get_by_id: {e}")
#             return None

#     @staticmethod
#     def create(data):
#         try:
#             # Manejo seguro de fecha nula
#             fecha = data.get('fecha_ingreso')
#             if fecha == '': 
#                 fecha = None

#             sql = text("""
#                 EXEC sp_CrearAgente
#                 @Nombre = :nombre,
#                 @Region = :region,
#                 @Puesto = :puesto,
#                 @Usuario = :usuario,
#                 @Contrasena = :pass,
#                 @FechaIngreso = :fecha,
#                 @Estado = :estado
#             """)
            
#             db.session.execute(sql, {
#                 'nombre': data['nombre_completo'],
#                 'region': data.get('region'),
#                 'puesto': data.get('puesto'),
#                 'usuario': data['usuario'],
#                 'pass': data['contrasena'],
#                 'fecha': fecha,
#                 'estado': data.get('estado')
#             })
            
#             db.session.commit()
#             return True
            
#         except Exception as e:
#             db.session.rollback()
#             print(f"Error create: {e}")
#             return False

#     @staticmethod
#     def update(agente_id, data):
#         try:
#             # Manejo seguro de fecha y contraseña vacía
#             fecha = data.get('fecha_ingreso')
#             if fecha == '': fecha = None
            
#             passwd = data.get('contrasena')
#             if passwd == '': passwd = None # El SP manejará el NULL ignorándolo

#             sql = text("""
#                 EXEC sp_ActualizarAgente
#                 @AgenteID = :id,
#                 @Nombre = :nombre,
#                 @Region = :region,
#                 @Puesto = :puesto,
#                 @Contrasena = :pass,
#                 @FechaIngreso = :fecha,
#                 @Estado = :estado
#             """)

#             db.session.execute(sql, {
#                 'id': agente_id,
#                 'nombre': data['nombre_completo'],
#                 'region': data.get('region'),
#                 'puesto': data.get('puesto'),
#                 'pass': passwd,
#                 'fecha': fecha,
#                 'estado': data.get('estado')
#             })
            
#             db.session.commit()
#             return True # Retornamos éxito
            
#         except Exception as e:
#             db.session.rollback()
#             print(f"Error update: {e}")
#             return False

#     @staticmethod
#     def delete(agente_id):
#         try:
#             sql = text("EXEC sp_EliminarAgente @AgenteID = :id")
#             db.session.execute(sql, {'id': agente_id})
#             db.session.commit()
#             return True
#         except Exception as e:
#             db.session.rollback()
#             print(f"Error delete: {e}")
#             return False
        
#     @staticmethod
#     def get_by_usuario(usuario):
#         try:
#             sql = text("EXEC sp_ObtenerAgentePorUsuario @Usuario = :usuario")
#             result = db.session.execute(sql, {'usuario': usuario})
#             row = result.mappings().first()
            
#             if row:
#                 agente = Agente()
#                 agente.agente_id = row['agente_id']
#                 agente.nombre_completo = row['nombre_completo']
#                 agente.usuario = row['usuario']
#                 agente.contrasena = row['contrasena']
#                 agente.puesto = row['puesto']
#                 return agente
#             return None
#         except Exception as e:
#             print(f"Error get_by_usuario: {e}")
#             return None


from app import db
from app.models.agente_model import Agente
from sqlalchemy.exc import IntegrityError

class AgenteRepository:
    
    @staticmethod
    def get_all():
        # Devuelve una lista de objetos Agente automáticamente
        return Agente.query.all()

    @staticmethod
    def get_by_id(agente_id):
        return Agente.query.get(agente_id)

    @staticmethod
    def get_by_usuario(usuario):
        return Agente.query.filter_by(usuario=usuario).first()

    @staticmethod
    def create(data):
        # Manejo de fecha vacía
        fecha = data.get('fecha_ingreso')
        if fecha == '': 
            fecha = None

        new_agente = Agente(
            nombre_completo=data['nombre_completo'],
            region=data.get('region'),
            puesto=data.get('puesto'),
            usuario=data['usuario'],
            contrasena=data['contrasena'], 
            fecha_ingreso=fecha,
            estado=data.get('estado')
        )
        
        try:
            db.session.add(new_agente)
            db.session.commit()
            # Retorna True para mantener compatibilidad con tu controlador actual
            return True 
        except IntegrityError:
            db.session.rollback()
            return False
        except Exception as e:
            db.session.rollback()
            print(f"Error creando agente: {e}")
            return False

    @staticmethod
    def update(agente_id, data):
        agente = Agente.query.get(agente_id)
        
        if agente:
            try:
                agente.nombre_completo = data['nombre_completo']
                agente.region = data.get('region')
                agente.puesto = data.get('puesto')
                
                # Solo actualizamos contraseña si enviaron algo nuevo
                nueva_pass = data.get('contrasena')
                if nueva_pass and nueva_pass.strip() != '':
                    agente.contrasena = nueva_pass
                
                # Manejo de fecha
                fecha = data.get('fecha_ingreso')
                if fecha == '': 
                    fecha = None
                agente.fecha_ingreso = fecha
                
                agente.estado = data.get('estado')
                
                db.session.commit()
                return True
            except Exception as e:
                db.session.rollback()
                print(f"Error actualizando agente: {e}")
                return False
                
        return False

    @staticmethod
    def delete(agente_id):
        agente = Agente.query.get(agente_id)
        if agente:
            try:
                db.session.delete(agente)
                db.session.commit()
                return True
            except Exception as e:
                db.session.rollback()
                print(f"Error eliminando agente: {e}")
                return False
        return False