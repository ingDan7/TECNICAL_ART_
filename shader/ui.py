# ui.py
import maya.cmds as cmds
import traceback

# Intentamos importar los módulos. Si fallan, la UI abre igual (modo seguro)
try:
    from shader.shader import limpiar_toons 
    from shader.random_color import randomizar_rampa_y_toon, importar_aplicar_randomizar
    from shader.configura_render import crear_camera, ejecutar_render, guardar_render
except ImportError as e:
    print(f"⚠️ Error importando módulos de Shader: {e}")
    # Funciones dummy para que no falle la UI si faltan archivos
    def limpiar_toons(): print("Dummy: Limpiar")
    def randomizar_rampa_y_toon(): print("Dummy: Randomizar")
    def importar_aplicar_randomizar(): print("Dummy: Importar")
    def crear_camera(n): print(f"Dummy: Cámara {n}")
    def ejecutar_render(): print("Dummy: Render")
    def guardar_render(n): print(f"Dummy: Guardar {n}")

class ToonUI:
    def __init__(self):
        self.window_name = "toonUI_modern"

    def show_message(self, msg, success=True):
        """Mensaje flotante estilo moderno"""
        color = (0.2, 0.8, 0.2) if success else (0.9, 0.5, 0.2)
        cmds.inViewMessage(amg=f"<hl>{msg}</hl>", pos='midCenter', fade=True, fadeStayTime=1500, backColor=color, fadeOutTime=1000)

    # Wrappers para manejar errores en los botones
    def _safe_exec(self, func, *args):
        try:
            func(*args) if args else func()
            self.show_message("✅ Acción completada")
        except Exception as e:
            self.show_message(f"❌ Error: {str(e)}", success=False)
            traceback.print_exc()

    def show(self):
        # 1. Gestión de ventana
        if cmds.window(self.window_name, exists=True):
            cmds.deleteUI(self.window_name)

        window = cmds.window(
            self.window_name, 
            title="🎨 AXIOMA SHADER & RENDER", 
            width=420, 
            height=500,
            sizeable=True
        )

        # 2. Scroll Layout
        scroll = cmds.scrollLayout(childResizable=True, verticalScrollBarThickness=10)
        main_layout = cmds.columnLayout(adjustableColumn=True, parent=scroll)

        # ==================== HEADER ====================
        header_layout = cmds.columnLayout(adjustableColumn=True, parent=main_layout, backgroundColor=(0.15, 0.15, 0.15))
        cmds.separator(height=10, style='none', parent=header_layout)
        cmds.text(label="TOON SHADER SYSTEM", height=30, align="center", font="fixedWidthFont", parent=header_layout)
        cmds.text(label="PASTEL & PENCIL SCRIBBLE LOOK", height=20, align="center", font="smallPlainLabelFont", parent=header_layout)
        cmds.separator(height=10, style='none', parent=header_layout)

        cmds.separator(height=15, style='in', parent=main_layout)

        # ==================== SHADERS (Estilo) ====================
        cmds.frameLayout(
            label="🖌️ ESTILO VISUAL", 
            collapse=False, collapsable=True,
            marginWidth=15, marginHeight=10,
            backgroundColor=(0.2, 0.2, 0.25),
            parent=main_layout
        )
        cmds.columnLayout(adj=True)

        # Botón Principal
        cmds.button(
            label="✨ IMPORTAR Y APLICAR TOONS",
            height=50,
            bgc=(0.5, 0.2, 0.8), # Morado Estilo
            command=lambda *args: self._safe_exec(importar_aplicar_randomizar)
        )

        cmds.separator(height=5, style='none')

        # Botón Secundario
        cmds.button(
            label="🎲 RANDOMIZAR COLORES",
            height=40,
            bgc=(0.3, 0.6, 0.8), # Azul claro
            command=lambda *args: self._safe_exec(randomizar_rampa_y_toon)
        )

        cmds.setParent("..") # Col
        cmds.setParent("..") # Frame

        cmds.separator(height=10, style='none', parent=main_layout)

        # ==================== RENDER (Producción) ====================
        cmds.frameLayout(
            label="🎬 CÁMARA Y RENDER", 
            collapse=False, collapsable=True,
            marginWidth=15, marginHeight=10,
            backgroundColor=(0.2, 0.25, 0.2),
            parent=main_layout
        )
        cmds.columnLayout(adj=True)

        cmds.button(
            label="📷 CREAR CÁMARA AUTOMÁTICA",
            height=35,
            bgc=(0.4, 0.4, 0.4),
            command=lambda *args: self._safe_exec(crear_camera, "axioma_carro")
        )

        cmds.separator(height=10, style='in')

        # Grid para Render y Guardar
        cmds.rowLayout(numberOfColumns=2, columnWidth2=(180, 180), adjustableColumn=1)
        
        cmds.button(
            label="🖼️ RENDERIZAR",
            height=50,
            bgc=(0.3, 0.7, 0.3), # Verde Render
            command=lambda *args: self._safe_exec(ejecutar_render)
        )

        cmds.button(
            label="💾 GUARDAR JPG",
            height=50,
            bgc=(0.2, 0.5, 0.5), # Cyan oscuro
            command=lambda *args: self._safe_exec(guardar_render, "render_toon")
        )

        cmds.setParent("..") # Row
        cmds.setParent("..") # Col
        cmds.setParent("..") # Frame

        cmds.separator(height=15, style='none', parent=main_layout)

        # ==================== MANTENIMIENTO ====================
        cmds.frameLayout(
            label="🧹 LIMPIEZA", 
            collapse=True, collapsable=True,
            marginWidth=15, marginHeight=10,
            parent=main_layout
        )
        cmds.columnLayout(adj=True)

        cmds.button(
            label="🗑️ ELIMINAR TODOS LOS TOONS",
            height=40,
            bgc=(0.8, 0.3, 0.3), # Rojo Alerta
            command=lambda *args: self._safe_exec(limpiar_toons)
        )

        cmds.setParent("..") # Col
        cmds.setParent("..") # Frame

        # ==================== FOOTER ====================
        cmds.separator(height=20, style='none', parent=main_layout)
        cmds.button(
            label="CERRAR",
            height=30,
            bgc=(0.2, 0.2, 0.2),
            command=lambda *args: cmds.deleteUI(window)
        )
        cmds.separator(height=10, style='none', parent=main_layout)

        cmds.showWindow(window)

# Para ejecutarlo
if __name__ == "__main__":
    ui = ToonUI()
    ui.show()