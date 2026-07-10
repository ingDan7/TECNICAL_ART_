# import maya.cmds as cmds
# import traceback

# class BevelController:
#     """
#     Controlador DEFINITIVO: Aplica y corrige en el mismo ciclo de ejecución.
#     """

#     def __init__(self):
#         self.objetos_a_biselar = [
#             "rueda_delantera_der", 
#             "rueda_trasera_der", 
#             "axioma_carro", 
#             "rueda_trasera_izq", 
#             "eje_delantero", 
#             "rueda_delantera_izq", 
#             "eje_trasero"
#         ]

#     def _verificar_objetos_existen(self):
#         objetos_existentes = []
#         for obj in self.objetos_a_biselar:
#             if cmds.objExists(obj):
#                 objetos_existentes.append(obj)
#             else:
#                 print(f"⚠️ Objeto NO encontrado: {obj}")
#         return objetos_existentes

#     def _forzar_atributos_correctos(self, bevel_node, segments):
#         """
#         Función auxiliar que OBLIGA al nodo a tener la configuración correcta,
#         ya sea nuevo o existente.
#         """
#         try:
#             node = bevel_node[0] if isinstance(bevel_node, list) else bevel_node
            
#             if not cmds.objExists(node):
#                 return

#             print(f"    ⚙️ FORZANDO ATRIBUTOS EN: {node}")
            
#             # 1. TOPOLOGÍA DE ESQUINAS (CRÍTICO PARA ARREGLAR NGONS)
#             # Cambiamos de 'Auto' (0) a 'Uniform' (1). Esto arregla el 99% de los fallos visuales.
#             cmds.setAttr(f"{node}.mitering", 1)      
#             cmds.setAttr(f"{node}.miterAlong", 1)    # Usar Normal en vez de Center
            
#             # 2. RELLENO Y SEGMENTOS
#             cmds.setAttr(f"{node}.fillNgons", 1)
#             cmds.setAttr(f"{node}.segments", segments)
#             cmds.setAttr(f"{node}.chamfer", 1)

#             # 3. FORZAR ACTUALIZACIÓN (DG DIRTY)
#             # Esto simula el "segundo clic". Obliga a Maya a recalcular el nodo AHORA.
#             cmds.dgdirty(node)
            
#         except Exception as e:
#             print(f"    ⚠️ Error ajustando atributos en {node}: {e}")

#     def aplicar_bevel_automatico(self, segments=2):
#         print(f"🔪 APLICANDO BEVEL ROBUSTO (Segments={segments})...")
        
#         objetos_existentes = self._verificar_objetos_existen()
        
#         if not objetos_existentes:
#             return False, "❌ No se encontraron objetos"
        
#         objetos_procesados = []
        
#         for obj in objetos_existentes:
#             try:
#                 print(f"🔧 Procesando: {obj}")
                
#                 # --- PASO 1: Limpieza preventiva ---
#                 # Fusionar vértices muy cercanos antes de empezar para evitar errores de cálculo
#                 cmds.polyMergeVertex(obj, d=0.001, alwaysMergeTwoVertices=True)
                
#                 # --- PASO 2: Verificar si ya existe el Bevel ---
#                 historia = cmds.listHistory(obj) or []
#                 bevel_nodes = cmds.ls(historia, type='polyBevel3') or cmds.ls(historia, type='polyBevel')
                
#                 if bevel_nodes:
#                     print(f"    ⚠️ Bevel detectado: {bevel_nodes}")
#                     # Si ya existe, usamos nuestra función de fuerza bruta para arreglarlo
#                     for node in bevel_nodes:
#                         self._forzar_atributos_correctos(node, segments)
                    
#                     objetos_procesados.append(obj)
#                     continue # Pasamos al siguiente objeto

#                 # --- PASO 3: Crear Nuevo Bevel (Si no existía) ---
#                 # Nota: Ponemos 'mitering=1' DESDE EL INICIO.
#                 print("    ✨ Creando nuevo nodo Bevel...")
#                 bevel_node = cmds.polyBevel3(
#                     obj,
#                     offset=0.2,
#                     offsetAsFraction=True,
#                     segments=segments,
#                     depth=1.0,
#                     mitering=1,             # <--- CLAVE: 1 = Uniform (NO USAR 0)
#                     miterAlong=1,           # <--- CLAVE: 1 = Normal
#                     chamfer=True,
#                     autoFit=True,
#                     roundness=0.5,
#                     mergeVertices=True,
#                     mergeVertexTolerance=0.001,
#                     fillNgons=True,
#                     constructionHistory=True,
#                     worldSpace=False,
#                     angleTolerance=180.0    # <--- Aumentado para asegurar bordes
#                 )

#                 # --- PASO 4: EJECUTAR LA CORRECCIÓN INMEDIATA ---
#                 # Incluso si lo acabamos de crear, ejecutamos la función de forzado
#                 # para asegurar que el grafo se actualice en este mismo frame.
#                 self._forzar_atributos_correctos(bevel_node, segments)
                
#                 # --- PASO 5: Cerrar bordes (Backup) ---
#                 try:
#                     cmds.polyCloseBorder(obj)
#                 except:
#                     pass
                
#                 # Suavizar visualización
#                 cmds.polySoftEdge(obj, a=30, ch=0)
                
#                 objetos_procesados.append(obj)
#                 print(f"    ✅ LISTO: {obj}")
                
#             except Exception as e:
#                 print(f"    ❌ Error crítico en {obj}: {e}")
#                 traceback.print_exc()

#         # Refrescar la vista forzosamente al final de todo el script
#         cmds.refresh(force=True)
        
#         return True, f"✅ Procesados {len(objetos_procesados)} objetos correctamente."

# # --- EJECUCIÓN ---
# controller = BevelController()
# # Si quieres probarlo desde cero, borra la historia de tus objetos primero (Edit > Delete by Type > History)
# controller.aplicar_bevel_automatico(segments=2)



import maya.cmds as cmds
import traceback

class BevelController:
    """
    Controlador DEFINITIVO: Aplica Bevel, corrige atributos y LIMPIA para Rigging.
    """

    def __init__(self):
        self.objetos_a_biselar = [
            "rueda_delantera_der", 
            "rueda_trasera_der", 
            "axioma_carro", 
            "rueda_trasera_izq", 
            "eje_delantero", 
            "rueda_delantera_izq", 
            "eje_trasero"
        ]

    def _verificar_objetos_existen(self):
        objetos_existentes = []
        for obj in self.objetos_a_biselar:
            if cmds.objExists(obj):
                objetos_existentes.append(obj)
            else:
                print(f"⚠️ Objeto NO encontrado: {obj}")
        return objetos_existentes

    def _forzar_atributos_correctos(self, bevel_node, segments):
        try:
            node = bevel_node[0] if isinstance(bevel_node, list) else bevel_node
            if not cmds.objExists(node): return

            # Configuración visual robusta
            cmds.setAttr(f"{node}.mitering", 1)      
            cmds.setAttr(f"{node}.miterAlong", 1)    
            cmds.setAttr(f"{node}.fillNgons", 1)
            cmds.setAttr(f"{node}.segments", segments)
            cmds.setAttr(f"{node}.chamfer", 1)
            cmds.dgdirty(node) # Forzar actualización
            
        except Exception as e:
            print(f"    ⚠️ Error ajustando atributos en {node}: {e}")

    def _preparar_para_rig(self, obj):
        """
        PASO CRÍTICO: Borra la historia y congela transformaciones.
        Esto evita que el objeto 'salte' cuando se le ponen huesos.
        """
        try:
            print(f"    🧹 Limpiando {obj} para Rigging...")
            
            # 1. Borrar Historia (Elimina el nodo polyBevel3 y deja solo la malla)
            cmds.delete(obj, ch=True)
            
            # 2. Congelar Transformaciones (Resetea escalas y rotaciones a 1 y 0)
            cmds.makeIdentity(obj, apply=True, t=1, r=1, s=1, n=0)
            
            # 3. Centrar Pivote (Opcional pero recomendado para rigs)
            cmds.xform(obj, centerPivots=True)
            
        except Exception as e:
            print(f"    ❌ Error preparando {obj} para rig: {e}")

    def aplicar_bevel_automatico(self, segments=2):
        print(f"🔪 APLICANDO BEVEL + LIMPIEZA RIG (Segments={segments})...")
        
        objetos_existentes = self._verificar_objetos_existen()
        if not objetos_existentes: return False, "❌ No se encontraron objetos"
        
        objetos_procesados = []
        
        for obj in objetos_existentes:
            try:
                print(f"🔧 Procesando: {obj}")
                
                # --- PASO 1: Limpieza preventiva ---
                cmds.polyMergeVertex(obj, d=0.001, alwaysMergeTwoVertices=True)
                
                # --- PASO 2: Verificar o Crear Bevel ---
                historia = cmds.listHistory(obj) or []
                bevel_nodes = cmds.ls(historia, type='polyBevel3') or cmds.ls(historia, type='polyBevel')
                
                node_to_process = None

                if bevel_nodes:
                    print(f"    ⚠️ Bevel existente detectado.")
                    node_to_process = bevel_nodes[0]
                else:
                    print("    ✨ Creando nuevo nodo Bevel...")
                    # Creamos el bevel
                    bevel_list = cmds.polyBevel3(
                        obj,
                        offset=0.2,
                        offsetAsFraction=True,
                        segments=segments,
                        depth=1.0,
                        mitering=1,
                        miterAlong=1,
                        chamfer=True,
                        autoFit=True,
                        roundness=0.5,
                        mergeVertices=True,
                        mergeVertexTolerance=0.001,
                        fillNgons=True,
                        constructionHistory=True, # Necesario temporalmente
                        worldSpace=False,
                        angleTolerance=180.0
                    )
                    node_to_process = bevel_list[0] if bevel_list else None

                # Ajustar atributos
                if node_to_process:
                    self._forzar_atributos_correctos(node_to_process, segments)

                # --- PASO 3: Limpieza Final (Backup visual) ---
                try: cmds.polyCloseBorder(obj)
                except: pass
                cmds.polySoftEdge(obj, a=30, ch=0) # ch=0 borra historia de soft edge inmediatamente
                
                # --- PASO 4: LA SOLUCIÓN AL DESFASE ---
                # Aquí "horneamos" el bevel para que deje de ser un nodo vivo
                # y pase a ser geometría pura.
                self._preparar_para_rig(obj)
                
                objetos_procesados.append(obj)
                print(f"    ✅ LISTO Y SEGURO PARA RIG: {obj}")
                
            except Exception as e:
                print(f"    ❌ Error crítico en {obj}: {e}")
                traceback.print_exc()

        cmds.refresh(force=True)
        return True, f"✅ Procesados y Limpiados {len(objetos_procesados)} objetos."

# --- EJECUCIÓN ---
if __name__ == "__main__":
    controller = BevelController()
    # Esto aplicará el bevel y borrará la historia inmediatamente para que el rig no falle.
    controller.aplicar_bevel_automatico(segments=2)