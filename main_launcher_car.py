# import maya.cmds as cmds
# import importlib
# import traceback
# import sys
# import os

# # =======================================================================
# # 📌 FIX: INCLUIR RUTA DEL SCRIPT EN PYTHON PATH
# # =======================================================================

# # 1. Obtener la ruta del directorio actual donde se está ejecutando este script.
# # Esto solo funciona si el script se ejecuta directamente (no desde un string o un entorno especial).
# try:
#     current_dir = os.path.dirname(__file__)
#     if current_dir and current_dir not in sys.path:
#         sys.path.append(current_dir)
#         print(f"✅ Añadido al Python Path: {current_dir}")
# except NameError:
#     # Esto ocurre si el código se ejecuta línea por línea o como una cadena (como a menudo en el Script Editor)
#     print("⚠️ No se pudo determinar la ruta automática. Asegúrate de que los módulos están accesibles.")
# except Exception as e:
#     print(f"Error al modificar sys.path: {e}")

# # =======================================================================
# # CONFIGURACIÓN: Lista de Módulos y sus Pestañas
# # =======================================================================

# MODULES_TO_LOAD = {
#     # Archivo: rig_carros\carro_rig_ui.py
#     "rig_carros.carro_rig_ui": "🚗 Rig", 
    
#     # Archivo: carros_Escena\ui.py
#     "carros_Escena.ui": "🏙️ Ciudad",
    
#     # Archivo: shader\ui.py
#     "shader.ui": "🎨 Shader",
    
#     # Archivo: Carros\ui_builder.py
#     "Carros.ui_builder": "⚙️ Builder", 
# }

# WINDOW_NAME = "axioma_main_launcher_win"
# TAB_LAYOUT_NAME = "axioma_tabs"

# def safe_reload_and_embed(module_name, parent_tab_layout, tab_label):
#     """
#     Carga o recarga un módulo (anidado o no) y llama a su función build_ui(parent) para incrustar 
#     la interfaz en la pestaña dada.
#     """
    
#     # 1. Limpiar Pestaña si ya existe contenido (Usamos el nombre limpio para el control)
#     tab_control_name = f"{module_name.replace('.', '_')}_control_layout"
#     if cmds.control(tab_control_name, exists=True):
#         cmds.deleteUI(tab_control_name, control=True)

#     # 2. Crear Layout Contenedor para la Pestaña
#     tab_scroll_layout = cmds.scrollLayout(
#         tab_control_name,
#         childResizable=True, 
#         verticalScrollBarThickness=10, 
#         parent=parent_tab_layout,
#     )
    
#     # 3. Asignar la etiqueta de la pestaña al scrollLayout
#     cmds.tabLayout(
#         parent_tab_layout, 
#         edit=True, 
#         tabLabel=(tab_scroll_layout, tab_label)
#     )
    
#     # 4. Dentro del scroll layout creamos un column layout
#     tab_parent_layout = cmds.columnLayout(adjustableColumn=True, parent=tab_scroll_layout)


#     try:
#         # A. LÓGICA DE CARGA/RECARGA ROBUSTA PARA MÓDULOS ANIDADOS
        
#         # Identificar la raíz del paquete (ej. 'rig_carros' de 'rig_carros.carro_rig_ui')
#         if '.' in module_name:
#             root_module = module_name.split('.')[0]
#         else:
#             root_module = module_name

#         if root_module in sys.modules:
#             # 🔄 PASO CLAVE: Borrar la raíz del paquete para forzar una recarga limpia
#             # Esto resuelve los errores de importación de clases viejas (CiudadUI, ToonUI)
#             for mod in list(sys.modules.keys()):
#                 if mod.startswith(root_module):
#                     del sys.modules[mod]
#             print(f"🔄 Paquete raíz '{root_module}' eliminado de memoria para recarga.")

#         # Importar módulo nuevo (o recargar el paquete raíz indirectamente)
#         module = importlib.import_module(module_name)
#         print(f"➕ Módulo '{module_name}' importado (versión fresca).")
            
#         # B. VERIFICAR FUNCIÓN REQUERIDA
#         if not hasattr(module, 'build_ui') or not callable(module.build_ui):
#             # ... (Mensaje de error: sin build_ui) ...
#             cmds.warning(f"⚠️ Módulo '{module_name}' sin función 'build_ui' requerida.")
#             cmds.text(label=f"❌ ERROR: El módulo '{module_name}' no tiene la función 'build_ui'.", 
#                       align="center", font="boldLabelFont", parent=tab_parent_layout)
#             return

#         # C. LLAMAR A LA FUNCIÓN DE CONSTRUCCIÓN DE UI
#         module.build_ui(parent=tab_parent_layout)
        
#     except ModuleNotFoundError as e:
#         # ... (Mensaje de error: módulo no encontrado) ...
#         cmds.warning(f"⚠️ No se pudo cargar el módulo '{module_name}': {e}")
#         cmds.text(label=f"❌ Módulo no encontrado: '{module_name}'", 
#                   align="center", font="boldLabelFont", parent=tab_parent_layout)
#         cmds.text(label="Asegúrate de que la carpeta raíz está en el PYTHONPATH.", 
#                   align="center", parent=tab_parent_layout)
#         traceback.print_exc(limit=1)
        
#     except Exception as e:
#         # ... (Mensaje de error: error de construcción) ...
#         cmds.warning(f"⚠️ Error desconocido al construir '{module_name}': {e}")
#         cmds.text(label=f"💥 ERROR DE CONSTRUCCIÓN en '{module_name}'", align="center", parent=tab_parent_layout)
#         traceback.print_exc(limit=3)


# # =======================================================================
# # FUNCIÓN PRINCIPAL DEL LANZADOR
# # =======================================================================

# def open_main_launcher():
#     """
#     Crea la ventana principal con pestañas y carga todos los módulos de UI.
#     """
    
#     # 1. Gestión de la Ventana
#     if cmds.window(WINDOW_NAME, exists=True):
#         cmds.deleteUI(WINDOW_NAME)
        
#     window = cmds.window(
#         WINDOW_NAME, 
#         title="🛠️ AXIOMA PRODUCTION TOOLKIT", 
#         width=450, 
#         height=650,
#         sizeable=True
#     )
    
#     # 2. Layout Principal de la Ventana
#     base_layout = cmds.columnLayout(adjustableColumn=True)
    
#     # 3. HEADER
#     cmds.columnLayout(adjustableColumn=True, parent=base_layout, backgroundColor=(0.1, 0.1, 0.1))
#     cmds.text(label="AXIOMA PIPELINE", height=35, align="center", font="boldLabelFont", backgroundColor=(0.15, 0.15, 0.15))
#     cmds.separator(height=5, style='in')
#     cmds.setParent(base_layout)
    
#     # 4. TAB LAYOUT
#     tabs = cmds.tabLayout(
#         TAB_LAYOUT_NAME, 
#         innerMarginWidth=5, 
#         innerMarginHeight=5,
#         parent=base_layout
#     )
    
#     # 5. Cargar cada módulo en su propia pestaña
#     for module_name, tab_label in MODULES_TO_LOAD.items():
#         # Llamamos a la función de carga segura para cada módulo
#         safe_reload_and_embed(module_name, tabs, tab_label)
        
#     # 6. FOOTER y Recarga
#     cmds.columnLayout(adjustableColumn=True, parent=base_layout)
#     cmds.separator(height=10, style='none')
#     cmds.button(
#         label="🔄 Recargar Todos los Módulos", 
#         height=30,
#         bgc=(0.15, 0.35, 0.5), # Azul para recarga
#         command=lambda *args: reload_all_modules_in_launcher()
#     )
#     cmds.separator(height=5, style='none')
    
#     # 7. Mostrar y centrar (o simplemente mostrar)
#     cmds.showWindow(window)
#     print("✅ Axioma Launcher abierto correctamente.")

# def reload_all_modules_in_launcher():
#     """
#     Recarga todos los módulos y reconstruye las pestañas.
#     """
#     if cmds.window(WINDOW_NAME, exists=True):
#         # 1. Recrear las pestañas (la función de carga ya se encarga de borrar las antiguas)
#         tabs = TAB_LAYOUT_NAME
        
#         # 2. Recargar cada módulo
#         for module_name, tab_label in MODULES_TO_LOAD.items():
#             safe_reload_and_embed(module_name, tabs, tab_label)
            
#         print("✅ Todos los módulos recargados y UI reconstruida.")
#     else:
#         # Si la ventana no existe, simplemente la abrimos
#         open_main_launcher()


# if __name__ == "__main__":
#     open_main_launcher()



import maya.cmds as cmds
import importlib
import traceback
import sys
import os

# =======================================================================
# 📌 FIX CRÍTICO: INCLUIR RUTA DEL SCRIPT EN PYTHON PATH
# =======================================================================

# ⚠️ ¡CRÍTICO! DEBES REEMPLAZAR ESTA RUTA CON LA RUTA REAL DE TU CARPETA
# Ejemplo: "C:/Users/danie/vscode-environment-for-maya"
ABSOLUTE_PATH = "C:/Users/danie/vscode-environment-for-maya" 

if not os.path.isdir(ABSOLUTE_PATH) or ABSOLUTE_PATH == "C:/Users/danie/vscode-environment-for-maya":
    print("⚠️ ¡ATENCIÓN! La ruta ABSOLUTA no está configurada o no es válida. EL LANZADOR FALLARÁ sin esta ruta.")
else:
    clean_path = os.path.normpath(ABSOLUTE_PATH).replace('\\', '/')
    if clean_path not in sys.path:
        sys.path.append(clean_path)
        print(f"✅ Ruta de módulos añadida manualmente: {clean_path}")
    else:
        print("✅ La ruta ya estaba en sys.path. Continuamos.")

# =======================================================================
# CONFIGURACIÓN: Lista de Módulos y sus Pestañas
# =======================================================================

MODULES_TO_LOAD = {
    # 🚨 ASUMIMOS que el archivo de UI es 'ui.py' en la carpeta 'rig_carros'
    # Si sigue fallando el error de 'carro_rig_utils', revisa la ruta ABSOLUTE_PATH
    "rig_carros.ui": "🚗 Rig", 
    
    # Este módulo ya fue corregido en tu UI para tener 'build_ui'
    "carros_Escena.ui": "🏙️ Ciudad",
    
    # Este módulo ya fue corregido en tu UI para tener 'build_ui'
    "shader.ui": "🎨 Shader",
    
    # 🚨 ASUMIMOS que es 'ui.py' en la carpeta 'Carros'
    # Si Carros.ui_builder no es el nombre correcto del archivo, cámbialo aquí.
    "Carros.ui_builder": "⚙️ Builder", 
}

WINDOW_NAME = "axioma_main_launcher_win"
TAB_LAYOUT_NAME = "axioma_tabs"

# =======================================================================
# LÓGICA DE CARGA Y RECARGA SEGURA (NO MODIFICAR - LÓGICA ROBUSTA)
# =======================================================================

def safe_reload_and_embed(module_name, parent_tab_layout, tab_label):
    """
    Carga o recarga un módulo (anidado o no) y llama a su función build_ui(parent) para incrustar 
    la interfaz en la pestaña dada.
    """
    
    # 1. Limpiar Pestaña si ya existe contenido
    tab_control_name = f"{module_name.replace('.', '_')}_control_layout"
    if cmds.control(tab_control_name, exists=True):
        cmds.deleteUI(tab_control_name, control=True)

    # 2. Crear Layout Contenedor para la Pestaña
    tab_scroll_layout = cmds.scrollLayout(
        tab_control_name,
        childResizable=True, 
        verticalScrollBarThickness=10, 
        parent=parent_tab_layout,
    )
    
    # 3. Asignar la etiqueta de la pestaña al scrollLayout
    cmds.tabLayout(
        parent_tab_layout, 
        edit=True, 
        tabLabel=(tab_scroll_layout, tab_label)
    )
    
    # 4. Dentro del scroll layout creamos un column layout
    tab_parent_layout = cmds.columnLayout(adjustableColumn=True, parent=tab_scroll_layout)


    try:
        # A. LÓGICA DE CARGA/RECARGA ROBUSTA PARA MÓDULOS ANIDADOS
        if '.' in module_name:
            root_module = module_name.split('.')[0]
        else:
            root_module = module_name

        if root_module in sys.modules:
            # Borrar la raíz del paquete y sus submódulos para forzar una recarga limpia
            for mod in list(sys.modules.keys()):
                if mod.startswith(root_module):
                    del sys.modules[mod]
            print(f"🔄 Paquete raíz '{root_module}' eliminado de memoria para recarga.")

        # Importar módulo
        module = importlib.import_module(module_name)
        print(f"➕ Módulo '{module_name}' importado (versión fresca).")
            
        # B. VERIFICAR FUNCIÓN REQUERIDA
        if not hasattr(module, 'build_ui') or not callable(module.build_ui):
            cmds.warning(f"⚠️ Módulo '{module_name}' sin función 'build_ui' requerida.")
            cmds.text(label=f"❌ ERROR: El módulo '{module_name}' no tiene la función 'build_ui'.", 
                      align="center", font="boldLabelFont", parent=tab_parent_layout)
            return

        # C. LLAMAR A LA FUNCIÓN DE CONSTRUCCIÓN DE UI
        module.build_ui(parent=tab_parent_layout)
        
    except ModuleNotFoundError as e:
        cmds.warning(f"⚠️ No se pudo cargar el módulo '{module_name}': {e}")
        cmds.text(label=f"❌ Módulo no encontrado: '{module_name}'", 
                  align="center", font="boldLabelFont", parent=tab_parent_layout)
        cmds.text(label="Asegúrate de que la carpeta raíz está en el PYTHONPATH.", 
                  align="center", parent=tab_parent_layout)
        traceback.print_exc(limit=1)
        
    except Exception as e:
        cmds.warning(f"⚠️ Error desconocido al construir '{module_name}': {e}")
        cmds.text(label=f"💥 ERROR DE CONSTRUCCIÓN en '{module_name}'", align="center", parent=tab_parent_layout)
        traceback.print_exc(limit=3)


# =======================================================================
# FUNCIÓN PRINCIPAL DEL LANZADOR
# =======================================================================

def open_main_launcher():
    """
    Crea la ventana principal con pestañas y carga todos los módulos de UI.
    """
    
    # 1. Gestión de la Ventana
    if cmds.window(WINDOW_NAME, exists=True):
        cmds.deleteUI(WINDOW_NAME)
        
    window = cmds.window(
        WINDOW_NAME, 
        title="🛠️ AXIOMA PRODUCTION TOOLKIT", 
        width=450, 
        height=650,
        sizeable=True
    )
    
    # 2. Layout Principal de la Ventana
    base_layout = cmds.columnLayout(adjustableColumn=True)
    
    # 3. HEADER
    cmds.columnLayout(adjustableColumn=True, parent=base_layout, backgroundColor=(0.1, 0.1, 0.1))
    cmds.text(label="AXIOMA PIPELINE", height=35, align="center", font="boldLabelFont", backgroundColor=(0.15, 0.15, 0.15))
    cmds.separator(height=5, style='in')
    cmds.setParent(base_layout)
    
    # 4. TAB LAYOUT
    tabs = cmds.tabLayout(
        TAB_LAYOUT_NAME, 
        innerMarginWidth=5, 
        innerMarginHeight=5,
        parent=base_layout
    )
    
    # 5. Cargar cada módulo en su propia pestaña
    for module_name, tab_label in MODULES_TO_LOAD.items():
        # Llamamos a la función de carga segura para cada módulo
        safe_reload_and_embed(module_name, tabs, tab_label)
        
    # 6. FOOTER y Recarga
    cmds.columnLayout(adjustableColumn=True, parent=base_layout)
    cmds.separator(height=10, style='none')
    cmds.button(
        label="🔄 Recargar Todos los Módulos", 
        height=30,
        bgc=(0.15, 0.35, 0.5), # Azul para recarga
        command=lambda *args: reload_all_modules_in_launcher()
    )
    cmds.separator(height=5, style='none')
    
    # 7. Mostrar y centrar (o simplemente mostrar)
    cmds.showWindow(window)
    print("✅ Axioma Launcher abierto correctamente.")

def reload_all_modules_in_launcher():
    """
    Recarga todos los módulos y reconstruye las pestañas.
    """
    if cmds.window(WINDOW_NAME, exists=True):
        tabs = TAB_LAYOUT_NAME
        
        for module_name, tab_label in MODULES_TO_LOAD.items():
            safe_reload_and_embed(module_name, tabs, tab_label)
            
        print("✅ Todos los módulos recargados y UI reconstruida.")
    else:
        open_main_launcher()


if __name__ == "__main__":
    open_main_launcher()