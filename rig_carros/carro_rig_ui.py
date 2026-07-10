



import maya.cmds as cmds
import traceback

class CarroRigUI:
    def __init__(self):
        self.window_name = "carro_rig_ui"
        
        # Callbacks - inicializados como funciones vacías
        self.on_crear_rig = self._callback_no_definido
        self.on_ajustar_rig = self._callback_no_definido
        self.on_limpiar_rig = self._callback_no_definido
        self.on_verificar_escena = self._callback_no_definido
        
        print("🎨 CarroRigUI Estilo Moderno inicializado")
    
    def _callback_no_definido(self):
        """Callback por defecto cuando no está definido"""
        cmds.confirmDialog(
            title="Función No Disponible", 
            message="❌ Esta función no está configurada aún.",
            button=["OK"]
        )

    def show_message(self, msg, success=True):
        """Mensaje flotante estilo moderno"""
        color = (0.2, 0.8, 0.2) if success else (0.9, 0.5, 0.2)
        cmds.inViewMessage(amg=f"<hl>{msg}</hl>", pos='midCenter', fade=True, fadeStayTime=1500, backColor=color, fadeOutTime=1000)
    
    def mostrar_interfaz_principal(self):
        """Construye la interfaz gráfica"""
        # 1. Gestión de ventana
        if cmds.window(self.window_name, exists=True):
            cmds.deleteUI(self.window_name)
        
        window = cmds.window(
            self.window_name, 
            title="🛠️ AXIOMA RIG SYSTEM", 
            width=420, 
            height=500,
            sizeable=True
        )
        
        # 2. Scroll Layout (Crucial para consistencia)
        scroll = cmds.scrollLayout(childResizable=True, verticalScrollBarThickness=10)
        main_layout = cmds.columnLayout(adjustableColumn=True, parent=scroll)
        
        # ==================== HEADER (Estilo Axioma) ====================
        header_layout = cmds.columnLayout(adjustableColumn=True, parent=main_layout, backgroundColor=(0.15, 0.15, 0.15))
        cmds.separator(height=10, style='none', parent=header_layout)
        cmds.text(label="SISTEMA DE RIG", height=30, align="center", font="fixedWidthFont", parent=header_layout)
        cmds.text(label="AUTOMATIZACIÓN DE CHASIS Y RUEDAS", height=20, align="center", font="smallPlainLabelFont", parent=header_layout)
        cmds.separator(height=10, style='none', parent=header_layout)
        
        cmds.separator(height=15, style='in', parent=main_layout)
        
        # ==================== DIAGNÓSTICO ====================
        cmds.frameLayout(
            label="🔍 DIAGNÓSTICO DE ESCENA", 
            collapse=False, collapsable=True,
            marginWidth=15, marginHeight=10,
            backgroundColor=(0.2, 0.25, 0.3), # Azul muy oscuro
            parent=main_layout
        )
        
        cmds.columnLayout(adj=True)
        
        cmds.text(
            label="Antes de crear el rig, verifica que el chasis y las ruedas tengan los nombres correctos.", 
            align="center", wordWrap=True, font="smallPlainLabelFont"
        )
        cmds.separator(height=10, style='none')

        cmds.button(
            label="📋 VERIFICAR ESTADO", 
            bgc=(0.2, 0.6, 1.0), # Azul brillante
            height=45,
            command=lambda *_: self.on_verificar_escena()
        )
        
        cmds.setParent("..") # Close column
        cmds.setParent("..") # Close frame
        
        cmds.separator(height=20, style='none', parent=main_layout)
        
        # ==================== RIG PRINCIPAL (Action Area) ====================
        cmds.frameLayout(
            label="⚡ ACCIONES PRINCIPALES", 
            collapse=False, collapsable=True,
            marginWidth=15, marginHeight=10,
            backgroundColor=(0.2, 0.2, 0.2),
            parent=main_layout
        )
        cmds.columnLayout(adj=True)
        
        # Botón principal (Estilo Naranja igual que 'Emerger')
        cmds.button(
            label="🎯 CREAR RIG COMPLETO", 
            bgc=(0.9, 0.6, 0.1), # Naranja Axioma
            height=60, # Extra grande
            command=lambda *_: self.on_crear_rig()
        )
        
        cmds.separator(height=15, style='in')
        
        # Botones secundarios en Grid
        cmds.rowLayout(numberOfColumns=2, columnWidth2=(180, 180), adjustableColumn=1)
        
        cmds.button(
            label="🔧 RE-AJUSTAR", 
            bgc=(0.8, 0.7, 0.2), # Amarillo
            height=40,
            command=lambda *_: self.on_ajustar_rig()
        )
        
        cmds.button(
            label="🗑️ ELIMINAR RIG", 
            bgc=(0.8, 0.3, 0.3), # Rojo
            height=40,
            command=lambda *_: self.on_limpiar_rig()
        )
        
        cmds.setParent("..") # Close row
        cmds.setParent("..") # Close column
        cmds.setParent("..") # Close frame
        
        cmds.separator(height=20, style='none', parent=main_layout)
        
        # ==================== INFORMACIÓN TÉCNICA ====================
        cmds.frameLayout(
            label="ℹ️ INFO TÉCNICA", 
            collapse=True, collapsable=True,
            marginWidth=15, marginHeight=10,
            parent=main_layout
        )
        cmds.columnLayout(adj=True)
        
        info_text = (
            "• Estructura Requerida:\n"
            "  - Geometría: 'axioma_carro'\n"
            "  - Ruedas: Nombres estándar\n\n"
            "• Sistema Generado:\n"
            "  - 10 Joints Deformación\n"
            "  - 11 Joints Drivers\n"
            "  - Controles NURBS"
        )
        cmds.text(label=info_text, align="left", font="smallPlainLabelFont")
        
        cmds.setParent("..") # Close column
        cmds.setParent("..") # Close frame
        
        # ==================== FOOTER ====================
        cmds.separator(height=20, style='none', parent=main_layout)
        cmds.button(
            label="CERRAR VENTANA", 
            bgc=(0.4, 0.4, 0.4),
            height=30,
            command=lambda *_: cmds.deleteUI(window)
        )
        cmds.separator(height=10, style='none', parent=main_layout)
        
        # Mostrar y centrar
        cmds.showWindow(window)
        self._centrar_ventana(window)
    
    def _centrar_ventana(self, window):
        """Centra la ventana en la pantalla"""
        try:
            width = cmds.window(window, q=True, width=True)
            height = cmds.window(window, q=True, height=True)
            main_window = cmds.window("MayaWindow", q=True, width=True, height=True)
            x = (main_window - width) // 2
            y = (main_window - height) // 2
            cmds.window(window, e=True, topLeftCorner=[x, y])
        except Exception:
            pass
    
    def conectar_callbacks(self, crear_rig=None, ajustar_rig=None, limpiar_rig=None, verificar_escena=None):
        """Conecta las funciones callback a los botones"""
        if crear_rig: self.on_crear_rig = crear_rig
        if ajustar_rig: self.on_ajustar_rig = ajustar_rig
        if limpiar_rig: self.on_limpiar_rig = limpiar_rig
        if verificar_escena: self.on_verificar_escena = verificar_escena
    
    def mostrar_mensaje_estado(self, titulo, mensaje, tipo="info"):
        """Muestra un mensaje de estado en la UI usando inViewMessage para consistencia"""
        exito = tipo == "exito"
        self.show_message(f"{titulo}: {mensaje}", success=exito)
        # Fallback a dialogo si es error critico
        if tipo == "error":
            cmds.confirmDialog(title=titulo, message=mensaje, button=["OK"], icon="critical")


# ============================================================================
# FUNCIONES DE INTEGRACIÓN (Lógica Original Mantenida)
# ============================================================================

def crear_ui_integrada():
    """Crea la UI integrada con el sistema de rig"""
    ui = CarroRigUI()
    
    try:
        # Importar e integrar con el sistema de rig
        # NOTA: Asegúrate que estos archivos existan en tu carpeta
        from rig_carros import crear_rig_carro, limpiar_rig_existente
        from carro_rig_utils import buscar_objetos_escena_filtrado
        
        def verificar_escena():
            try:
                chasis, ruedas, ejes = buscar_objetos_escena_filtrado()
                
                # Resumen simple para inViewMessage
                if chasis and len(ruedas) >= 4:
                    ui.mostrar_mensaje_estado("Escena OK", f"Chasis y {len(ruedas)} ruedas listos", "exito")
                else:
                    ui.mostrar_mensaje_estado("Faltan Objetos", "Revisa Nombres (axioma_carro)", "error")
                    
                # Detalle en consola
                print(f"Diagnostico: Chasis={chasis}, Ruedas={len(ruedas)}")

            except Exception as e:
                ui.mostrar_mensaje_estado("Error", str(e), "error")
        
        def crear_rig():
            try:
                res = crear_rig_carro()
                if res: ui.mostrar_mensaje_estado("Rig Creado", "Sistema listo para animar", "exito")
                else: ui.mostrar_mensaje_estado("Fallo", "No se pudo crear el rig", "error")
            except Exception as e:
                ui.mostrar_mensaje_estado("Error Critico", str(e), "error")
        
        def limpiar_rig():
            try:
                res = limpiar_rig_existente()
                ui.mostrar_mensaje_estado("Limpieza", "Rig eliminado correctamente", "info")
            except Exception as e:
                ui.mostrar_mensaje_estado("Error", str(e), "error")
        
        def ajustar_rig():
            ui.mostrar_mensaje_estado("En desarrollo", "Funcion ajustar pendiente", "info")
        
        ui.conectar_callbacks(
            crear_rig=crear_rig,
            ajustar_rig=ajustar_rig,
            limpiar_rig=limpiar_rig,
            verificar_escena=verificar_escena
        )
        
    except ImportError as e:
        print(f"⚠️ Modo Standalone (Sin backend): {e}")
    
    return ui

def mostrar_ui_standalone():
    ui = CarroRigUI()
    ui.mostrar_interfaz_principal()
    return ui

if __name__ == "__main__":
    try:
        mostrar_ui_standalone()
    except Exception as e:
        print(f"Error: {e}")