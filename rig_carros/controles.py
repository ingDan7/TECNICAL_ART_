import maya.cmds as cmds

class ModuloControles:
    """
    Genera controles y conecta las cadenas:
    1. Curva REDONDA (Movimiento) -> Mueve al Driver Joint
    2. Curva CUADRADA (Deformación) -> Hija del Driver, Mueve al Deform Joint
    """
    def __init__(self, core):
        self.core = core

    def crear_y_conectar_controles(self):
        print("➰ Generando controles Redondos y Cuadrados...")
        
        # Grupo temporal para ordenar mientras se crean
        grp_main = "TEMP_CONTROLES_GRP"
        if not cmds.objExists(grp_main): cmds.group(em=1, n=grp_main)

        # Iteramos sobre los joints deformación disponibles
        for i, deform_jnt in self.core.joints_deform.items():
            if not cmds.objExists(deform_jnt): continue
            
            # Buscar el driver correspondiente
            driver_jnt = self.core.joints_driver.get(i)
            if not driver_jnt: continue # Si no hay driver, saltamos (ej. joint 11)

            # --- A. CONTROL DE MOVIMIENTO (Redondo) ---
            # Este control mueve al hueso Driver (Amarillo)
            ctrl_mov_name = f"ctrl_mov_{i}"
            
            # Ruedas miran en X, el resto en Y (suelo)
            normal_axis = (1, 0, 0) if i in [6, 7, 8, 9] else (0, 1, 0)
            radio = 1.3 if i in [6, 7, 8, 9] else 2.5
            
            ctrl_mov = cmds.circle(n=ctrl_mov_name, nr=normal_axis, r=radio)[0]
            grp_mov = cmds.group(ctrl_mov, n=f"grp_mov_{i}")
            
            # Color Azul
            cmds.setAttr(f"{ctrl_mov}.overrideEnabled", 1)
            cmds.setAttr(f"{ctrl_mov}.overrideColor", 6)
            
            # Alinear al Driver y Conectar
            cmds.matchTransform(grp_mov, driver_jnt)
            cmds.parentConstraint(ctrl_mov, driver_jnt, mo=True)
            cmds.scaleConstraint(ctrl_mov, driver_jnt, mo=True)
            
            # Guardar en diccionario del Core
            self.core.controles[f"mov_{i}"] = {'ctrl': ctrl_mov, 'grp': grp_mov}
            try: cmds.parent(grp_mov, grp_main)
            except: pass


            # --- B. CONTROL DE DEFORMACION (Cuadrado) ---
            # Este control es para "Tweaks". Sigue al driver, pero deforma la malla.
            ctrl_skin_name = f"ctrl_skin_{i}"
            
            ctrl_skin = self._dibujar_cuadrado(ctrl_skin_name)
            grp_skin = cmds.group(ctrl_skin, n=f"grp_skin_{i}")
            
            # Color Rojo y más pequeño
            cmds.setAttr(f"{ctrl_skin}.overrideEnabled", 1)
            cmds.setAttr(f"{ctrl_skin}.overrideColor", 13)
            cmds.setAttr(f"{grp_skin}.scale", 0.6, 0.6, 0.6)
            
            # Alinear al Deform Joint
            cmds.matchTransform(grp_skin, deform_jnt)
            
            # LÓGICA CLAVE:
            # 1. El DRIVER joint mueve al GRUPO del cuadrado (Para que el tweak viaje con el carro)
            cmds.parentConstraint(driver_jnt, grp_skin, mo=True)
            cmds.scaleConstraint(driver_jnt, grp_skin, mo=True)
            
            # 2. El CONTROL cuadrado mueve al DEFORM joint (Skin)
            cmds.parentConstraint(ctrl_skin, deform_jnt, mo=True)
            cmds.scaleConstraint(ctrl_skin, deform_jnt, mo=True)
            
            self.core.controles[f"skin_{i}"] = {'ctrl': ctrl_skin, 'grp': grp_skin}
            try: cmds.parent(grp_skin, grp_main)
            except: pass

        print("✅ Controles creados y conectados.")

    def _dibujar_cuadrado(self, name):
        """Dibuja una curva lineal cuadrada"""
        puntos = [(-1,0,-1), (1,0,-1), (1,0,1), (-1,0,1), (-1,0,-1)]
        return cmds.curve(n=name, d=1, p=puntos)

    def emparentar_controles_movimiento(self):
        """Recrea la jerarquía solo para los controles Azules (Redondos)"""
        jerarquia = {
            "mov_1": ["mov_2", "mov_4", "mov_10"], # Chasis -> Ejes y Techo
            "mov_2": ["mov_3", "mov_6", "mov_7"], 
            "mov_4": ["mov_5", "mov_8", "mov_9"],
            "mov_11": ["mov_1"] # Root -> Chasis
        }
        
        # Crear control Root Global (11) si no existe en el loop anterior
        if "mov_11" not in self.core.controles and cmds.objExists("drv_joint_11"):
             # Crear logica rapida para el Root
             c = cmds.circle(n="ctrl_global", nr=(0,1,0), r=4)[0]
             g = cmds.group(c, n="grp_global")
             cmds.matchTransform(g, "drv_joint_11")
             cmds.parentConstraint(c, "drv_joint_11", mo=True)
             cmds.scaleConstraint(c, "drv_joint_11", mo=True)
             self.core.controles["mov_11"] = {'ctrl': c, 'grp': g}

        for padre, hijos in jerarquia.items():
            if padre in self.core.controles:
                padre_ctrl = self.core.controles[padre]['ctrl']
                for hijo in hijos:
                    if hijo in self.core.controles:
                        hijo_grp = self.core.controles[hijo]['grp']
                        try: cmds.parent(hijo_grp, padre_ctrl)
                        except: pass