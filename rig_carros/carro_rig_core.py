import maya.cmds as cmds
# Nota: Si moviste la lógica de controles a cadena_joints, ya no necesitas usar curvas_control
from . import cadena_joints, jerarquia, skinning 
from carro_rig_utils import buscar_objetos_escena_filtrado

class CarroRigCore:
    """Núcleo principal del sistema de rig - Actualizado para nuevo flujo sin drivers duplicados"""
    
    def __init__(self):
        print("🔧 CarroRigCore inicializado")
        self.joints_deform = {}
        # self.joints_driver = {}  <-- Ya no se usa
        self.controles = {}
        
        # Inicializar módulos
        # Asumimos que la lógica de controles ahora vive en ModuloCadenas 
        # (basado en el código del paso anterior)
        self.cadenas = cadena_joints.ModuloCadenas(self)
        self.jerarquia = jerarquia.ModuloJerarquia(self)
        self.skinning = skinning.ModuloSkinning(self)
    
    def limpiar_rig_existente(self):
        """Limpia cualquier rig existente en la escena"""
        print("🗑️ Limpiando rig existente...")
        
        elementos_eliminar = [
            "RIG_CARRO_GRP", "JOINTS_GRP", "CONTROLES_GRP", "GRP_CONTROLES", "GRP_GEO"
        ]
        
        # Limpieza profunda de nodos sueltos si quedaron fuera de grupos
        for i in range(1, 15):
            elementos_eliminar.extend([
                f"joint_{i}", f"drv_joint_{i}", 
                f"ctrl_joint_{i}", f"ctrl_root", "joint_root"
            ])
        
        eliminados = 0
        for elemento in elementos_eliminar:
            if cmds.objExists(elemento):
                try:
                    cmds.delete(elemento)
                    eliminados += 1
                except Exception:
                    continue
        
        print(f"✅ {eliminados} elementos eliminados")
        return eliminados
    
    def crear_rig_completo(self, chasis=None, ruedas=None, ejes=None):
        """Función maestra que ejecuta todo el pipeline del rig"""
        print("\n" + "="*60)
        print("🚗 INICIANDO CREACIÓN DE RIG (FLUJO SIMPLIFICADO)")
        print("="*60)
        
        # 1. Limpieza previa
        self.limpiar_rig_existente()
        
        # 2. Buscar objetos si no se proporcionaron
        if chasis is None or ruedas is None:
            chasis, ruedas, ejes = buscar_objetos_escena_filtrado()
        
        if not chasis:
            cmds.confirmDialog(title="Error", message="❌ No se encontró chasis", button=["OK"])
            return False
        
        try:
            # ====================================================
            # 🚨 AQUÍ ESTÁ EL CAMBIO CLAVE EN LOS PASOS 🚨
            # Eliminamos 'crear_cadena_drivers' y usamos el nuevo flujo
            # ====================================================
            pasos = [
                # 1. Crear Joints (Deformación)
                ("Cadena de Deformación", self.cadenas.crear_cadena_deformacion, (chasis, ruedas, ejes)),
                
                # 2. Crear Controles (Directamente sobre los joints)
                # Nota: En el código anterior, crear_controles no pedía argumentos, usaba self.core
                ("Creación de Controles", self.cadenas.crear_controles, ()),
                
                # 3. Conectar (Constraint Parent/Scale de Control a Joint)
                ("Conexión Control->Joint", self.cadenas.conectar_controles_a_deformacion, ()),
                
                # 4. Organización y Limpieza
                ("Organización Jerarquía", self.jerarquia.organizar_jerarquia, ()),
                
                # 5. Skinning (Unir geometría a joints)
                ("Skinning", self.skinning.aplicar_skinning, (chasis, ruedas, ejes))
            ]
            
            for nombre_paso, funcion, argumentos in pasos:
                print(f"\n🔧 Ejecutando: {nombre_paso}...")
                # Verificación de seguridad por si la función no existe
                if not hasattr(funcion.__self__, funcion.__name__):
                     raise AttributeError(f"La función {funcion.__name__} no existe en el módulo.")

                if not funcion(*argumentos):
                    self._manejar_error(nombre_paso)
                    return False
            
            # Éxito
            self._mostrar_exito(chasis, ruedas, ejes)
            return True
            
        except Exception as e:
            print(f"\n❌ ERROR CRÍTICO: {e}")
            import traceback
            traceback.print_exc()
            cmds.confirmDialog(title="Error", message=f"❌ Error Crítico:\n{str(e)}", button=["OK"])
            return False
    
    def _manejar_error(self, paso):
        error_msg = f"❌ Error en el paso: {paso}"
        print(error_msg)
        cmds.confirmDialog(title="Error", message=error_msg, button=["OK"])
    
    def _mostrar_exito(self, chasis, ruedas, ejes):
        print("\n" + "="*60)
        print("✅ RIG COMPLETADO EXITOSAMENTE")
        print("="*60)
        
        print(f"""
📊 RESUMEN:
  • Joints Deformación: {len(self.joints_deform)}
  • Controles: {len(self.controles)}
  • Geometría: {chasis} + {len(ruedas)} ruedas + {len(ejes)} ejes
        """)
        
        cmds.confirmDialog(
            title="Éxito", 
            message="✅ Rig creado exitosamente\n\n"
                    "El sistema ahora usa Controles directos\n"
                    "sobre la cadena de deformación.", 
            button=["OK"]
        )

# Funciones globales
def crear_rig_carro():
    core = CarroRigCore()
    return core.crear_rig_completo()

def limpiar_rig_existente():
    core = CarroRigCore()
    return core.limpiar_rig_existente()