# import maya.cmds as cmds
# from carro_rig_utils import (
#     get_face_center, align_joint_to_position, 
#     align_to_object_center, create_control
# )

# class ModuloCadenas:
#     """
#     Maneja la creación de joints y controles.
#     VERSIÓN: Sin Joint 10 (Techo).
#     """
    
#     def __init__(self, core):
#         self.core = core
#         self.color_center = 17 
#         self.color_side = 6 
    
#     # ==========================================================
#     # 1. CREACIÓN DE JOINTS (DEFORMACIÓN)
#     # ==========================================================
#     def crear_cadena_deformacion(self, chasis, ruedas, ejes):
#         print("🦴 Creando Cadena de Deformación (Sin Techo)...")
#         try:
#             # 1. Joint Raíz
#             self.core.joints_deform[1] = self._crear_joint("joint_1", get_face_center(chasis, 3))
            
#             # 2. Joints Principales (Ejes y Puntas)
#             joints_config = [
#                 (2, "eje_delantero", [3, 0, 0]),
#                 (4, "eje_trasero", [-3, 0, 0]),
#                 (3, None, None, lambda: get_face_center(chasis, 6)),
#                 (5, None, None, lambda: get_face_center(chasis, 16))
#             ]
#             for config in joints_config:
#                 self._crear_joint_principal(*config)
            
#             # 3. Joints de Ruedas
#             ruedas_config = [
#                 (6, "rueda_delantera_der"), (7, "rueda_delantera_izq"), 
#                 (8, "rueda_trasera_izq"), (9, "rueda_trasera_der")
#             ]
#             for joint_id, rueda_name in ruedas_config:
#                 self._crear_joint_rueda(joint_id, rueda_name)
            
#             # NOTA: Se eliminó el paso de crear joint_10
            
#             # 4. Jerarquía interna inicial
#             self._construir_jerarquia_joints()
            
#             print(f"✅ Cadena creada ({len(self.core.joints_deform)} joints).")
#             return True
#         except Exception as e:
#             print(f"❌ Error en cadena deformación: {e}")
#             return False

#     def _crear_joint(self, nombre, posicion):
#         cmds.select(clear=True)
#         jnt = cmds.joint(name=nombre)
#         align_joint_to_position(jnt, posicion)
#         cmds.makeIdentity(jnt, apply=True, t=1, r=1, s=1, n=0)
#         return jnt

#     def _crear_joint_principal(self, joint_id, target_obj, fallback_offset=None, custom_pos=None):
#         if custom_pos:
#             posicion = custom_pos()
#         elif target_obj and cmds.objExists(target_obj):
#             posicion = align_to_object_center(target_obj)
#         else:
#             pos_raiz = cmds.xform("joint_1", q=True, ws=True, t=True)
#             posicion = [pos_raiz[0] + fallback_offset[0], pos_raiz[1] + fallback_offset[1], pos_raiz[2] + fallback_offset[2]]
        
#         self.core.joints_deform[joint_id] = self._crear_joint(f"joint_{joint_id}", posicion)

#     def _crear_joint_rueda(self, joint_id, rueda_name):
#         target = rueda_name if cmds.objExists(rueda_name) else None
#         if target:
#             posicion = align_to_object_center(target)
#         else:
#             parent_id = 2 if joint_id <= 7 else 4
#             pos_parent = cmds.xform(f"joint_{parent_id}", q=True, ws=True, t=True)
#             offset_y = -1.5 if joint_id in [6, 9] else 1.5
#             posicion = [pos_parent[0], pos_parent[1] - 1, pos_parent[2] + offset_y]
        
#         self.core.joints_deform[joint_id] = self._crear_joint(f"joint_{joint_id}", posicion)

#     def _construir_jerarquia_joints(self):
#         # Se eliminó "joint_10" de la lista de hijos de "joint_1"
#         jerarquia = {
#             "joint_1": ["joint_2", "joint_4"], 
#             "joint_2": ["joint_3", "joint_6", "joint_7"],
#             "joint_4": ["joint_5", "joint_8", "joint_9"]
#         }
#         for padre, hijos in jerarquia.items():
#             if cmds.objExists(padre):
#                 for hijo in hijos:
#                     if cmds.objExists(hijo):
#                         try: cmds.parent(hijo, padre)
#                         except: pass

#     # ==========================================================
#     # 2. CREACIÓN DE CONTROLES
#     # ==========================================================
#     def crear_controles(self):
#         print("🎮 Generando Controles...")
        
#         grp_controles = "CONTROLES_GRP"
#         if not cmds.objExists(grp_controles):
#             cmds.group(em=1, n=grp_controles)

#         # Control ROOT
#         ctrl_root, grp_root = create_control("ctrl_root", [0,0,0], radius=4.0, color_index=self.color_center)
#         pos_j1 = cmds.xform("joint_1", q=True, ws=True, t=True)
#         cmds.xform(grp_root, ws=True, t=(pos_j1[0], 0, pos_j1[2]))
#         cmds.parent(grp_root, grp_controles)
#         self.core.controles["root"] = {'ctrl': ctrl_root, 'grp': grp_root}

#         # Iterar sobre los joints (El 10 ya no existe en el diccionario, así que lo salta solo)
#         for i, joint_name in self.core.joints_deform.items():
#             if not cmds.objExists(joint_name): continue

#             is_rueda = i in [6, 7, 8, 9]
#             color = self.color_side if is_rueda else self.color_center
#             radio = 1.3 if is_rueda else 2.5
            
#             ctrl_name = f"ctrl_{i}"
#             pos = cmds.xform(joint_name, q=True, ws=True, t=True)
#             ctrl, grp = create_control(ctrl_name, pos, radius=radio, color_index=color)
            
#             if is_rueda:
#                 cmds.rotate(0, 0, 90, grp, r=True, os=True)
            
#             self.core.controles[i] = {'ctrl': ctrl, 'grp': grp}

#         self._emparentar_controles()
#         print(f"✅ Controles creados.")
#         return True

#     def _emparentar_controles(self):
#         # Se eliminó el 10 de la lista del ID 1
#         jerarquia_ctrls = {
#             "root": [1],       
#             1: [2, 4],         # Chasis -> Ejes (Sin Techo)
#             2: [3, 6, 7],      
#             4: [5, 8, 9]       
#         }
        
#         for id_padre, ids_hijos in jerarquia_ctrls.items():
#             if id_padre in self.core.controles:
#                 padre_ctrl = self.core.controles[id_padre]['ctrl']
#                 for id_hijo in ids_hijos:
#                     if id_hijo in self.core.controles:
#                         hijo_grp = self.core.controles[id_hijo]['grp']
#                         try: cmds.parent(hijo_grp, padre_ctrl)
#                         except: pass

#     # ==========================================================
#     # 3. CONEXIÓN
#     # ==========================================================
#     def conectar_controles_a_deformacion(self):
#         print("🔗 Conectando Controles -> Joints...")
#         for i, data in self.core.controles.items():
#             if i == "root": continue
            
#             ctrl = data['ctrl']
#             joint = self.core.joints_deform.get(i)
            
#             if joint and cmds.objExists(joint):
#                 cmds.parentConstraint(ctrl, joint, mo=True)
#                 cmds.scaleConstraint(ctrl, joint, mo=True)
        
#         print("✅ Conexiones finalizadas.")
#         return True




import maya.cmds as cmds
from carro_rig_utils import (
    get_face_center, align_joint_to_position, 
    align_to_object_center, create_control
)

class ModuloCadenas:
    """
    Maneja la creación de joints y controles.
    VERSIÓN: A PRUEBA DE BEVEL (Usa Bounding Box en vez de Face ID).
    """
    
    def __init__(self, core):
        self.core = core
        self.color_center = 17 
        self.color_side = 6 
    
    def _obtener_bordes_chasis(self, chasis):
        """
        Calcula matemáticamente dónde están el frente y atrás
        basándose en el tamaño total del objeto (Bounding Box).
        """
        if not cmds.objExists(chasis): return [0,0,0], [0,0,0]
        
        # Obtener la caja límite exacta (xmin, ymin, zmin, xmax, ymax, zmax)
        bb = cmds.exactWorldBoundingBox(chasis)
        
        centro = [(bb[0]+bb[3])/2, (bb[1]+bb[4])/2, (bb[2]+bb[5])/2]
        z_min = bb[2] # Parte de atrás (o frente dependiendo del eje)
        z_max = bb[5] # Parte de adelante
        
        # Asumimos que Z positivo es frente. Si es al revés, esto se invertirá visualmente pero funcionará.
        pos_frente = [centro[0], centro[1], z_max]
        pos_atras = [centro[0], centro[1], z_min]
        
        return centro, pos_frente, pos_atras

    # ==========================================================
    # 1. CREACIÓN DE JOINTS (DEFORMACIÓN)
    # ==========================================================
    def crear_cadena_deformacion(self, chasis, ruedas, ejes):
        print("🦴 Creando Cadena de Deformación (Modo Bounding Box)...")
        try:
            # Calcular posiciones matemáticas (Estables con o sin Bevel)
            centro_chasis, pos_frente, pos_atras = self._obtener_bordes_chasis(chasis)
            
            # 1. Joint Raíz -> EN EL CENTRO EXACTO DEL OBJETO
            # ANTES: get_face_center(chasis, 3) -> ERROR con Bevel
            # AHORA: centro_chasis -> PERFECTO con Bevel
            self.core.joints_deform[1] = self._crear_joint("joint_1", centro_chasis)
            
            # 2. Joints Principales
            # Usamos las posiciones calculadas en vez de buscar caras aleatorias
            joints_config = [
                (2, "eje_delantero", [3, 0, 0]), # Offset manual desde el centro
                (4, "eje_trasero", [-3, 0, 0]),  # Offset manual desde el centro
                
                # Joint 3 (Punta Frente): Usamos el borde calculado del Bounding Box
                (3, None, None, lambda: pos_frente),
                
                # Joint 5 (Punta Atrás): Usamos el borde calculado del Bounding Box
                (5, None, None, lambda: pos_atras)
            ]
            
            for config in joints_config:
                self._crear_joint_principal(*config)
            
            # 3. Joints de Ruedas
            ruedas_config = [
                (6, "rueda_delantera_der"), (7, "rueda_delantera_izq"), 
                (8, "rueda_trasera_izq"), (9, "rueda_trasera_der")
            ]
            for joint_id, rueda_name in ruedas_config:
                self._crear_joint_rueda(joint_id, rueda_name)
            
            # 4. Jerarquía
            self._construir_jerarquia_joints()
            
            print(f"✅ Cadena creada sin desfases.")
            return True
        except Exception as e:
            print(f"❌ Error en cadena deformación: {e}")
            return False

    def _crear_joint(self, nombre, posicion):
        cmds.select(clear=True)
        jnt = cmds.joint(name=nombre)
        align_joint_to_position(jnt, posicion)
        cmds.makeIdentity(jnt, apply=True, t=1, r=1, s=1, n=0)
        return jnt

    def _crear_joint_principal(self, joint_id, target_obj, fallback_offset=None, custom_pos=None):
        if custom_pos:
            # Si pasamos una función lambda, la ejecutamos
            posicion = custom_pos() if callable(custom_pos) else custom_pos
        elif target_obj and cmds.objExists(target_obj):
            posicion = align_to_object_center(target_obj)
        else:
            pos_raiz = cmds.xform("joint_1", q=True, ws=True, t=True)
            posicion = [pos_raiz[0] + fallback_offset[0], pos_raiz[1] + fallback_offset[1], pos_raiz[2] + fallback_offset[2]]
        
        self.core.joints_deform[joint_id] = self._crear_joint(f"joint_{joint_id}", posicion)

    def _crear_joint_rueda(self, joint_id, rueda_name):
        target = rueda_name if cmds.objExists(rueda_name) else None
        if target:
            posicion = align_to_object_center(target)
        else:
            parent_id = 2 if joint_id <= 7 else 4
            pos_parent = cmds.xform(f"joint_{parent_id}", q=True, ws=True, t=True)
            offset_y = -1.5 if joint_id in [6, 9] else 1.5
            posicion = [pos_parent[0], pos_parent[1] - 1, pos_parent[2] + offset_y]
        
        self.core.joints_deform[joint_id] = self._crear_joint(f"joint_{joint_id}", posicion)

    def _construir_jerarquia_joints(self):
        jerarquia = {
            "joint_1": ["joint_2", "joint_4"], 
            "joint_2": ["joint_3", "joint_6", "joint_7"],
            "joint_4": ["joint_5", "joint_8", "joint_9"]
        }
        for padre, hijos in jerarquia.items():
            if cmds.objExists(padre):
                for hijo in hijos:
                    if cmds.objExists(hijo):
                        try: cmds.parent(hijo, padre)
                        except: pass

    # ==========================================================
    # 2. CREACIÓN DE CONTROLES
    # ==========================================================
    def crear_controles(self):
        print("🎮 Generando Controles...")
        
        grp_controles = "CONTROLES_GRP"
        if not cmds.objExists(grp_controles):
            cmds.group(em=1, n=grp_controles)

        ctrl_root, grp_root = create_control("ctrl_root", [0,0,0], radius=4.0, color_index=self.color_center)
        pos_j1 = cmds.xform("joint_1", q=True, ws=True, t=True)
        cmds.xform(grp_root, ws=True, t=(pos_j1[0], 0, pos_j1[2]))
        cmds.parent(grp_root, grp_controles)
        self.core.controles["root"] = {'ctrl': ctrl_root, 'grp': grp_root}

        for i, joint_name in self.core.joints_deform.items():
            if not cmds.objExists(joint_name): continue

            is_rueda = i in [6, 7, 8, 9]
            color = self.color_side if is_rueda else self.color_center
            radio = 1.3 if is_rueda else 2.5
            
            ctrl_name = f"ctrl_{i}"
            pos = cmds.xform(joint_name, q=True, ws=True, t=True)
            ctrl, grp = create_control(ctrl_name, pos, radius=radio, color_index=color)
            
            if is_rueda:
                cmds.rotate(0, 0, 90, grp, r=True, os=True)
            
            self.core.controles[i] = {'ctrl': ctrl, 'grp': grp}

        self._emparentar_controles()
        print(f"✅ Controles creados.")
        return True

    def _emparentar_controles(self):
        jerarquia_ctrls = {
            "root": [1],       
            1: [2, 4],
            2: [3, 6, 7],      
            4: [5, 8, 9]       
        }
        
        for id_padre, ids_hijos in jerarquia_ctrls.items():
            if id_padre in self.core.controles:
                padre_ctrl = self.core.controles[id_padre]['ctrl']
                for id_hijo in ids_hijos:
                    if id_hijo in self.core.controles:
                        hijo_grp = self.core.controles[id_hijo]['grp']
                        try: cmds.parent(hijo_grp, padre_ctrl)
                        except: pass

    # ==========================================================
    # 3. CONEXIÓN
    # ==========================================================
    def conectar_controles_a_deformacion(self):
        print("🔗 Conectando Controles -> Joints...")
        for i, data in self.core.controles.items():
            if i == "root": continue
            
            ctrl = data['ctrl']
            joint = self.core.joints_deform.get(i)
            
            if joint and cmds.objExists(joint):
                cmds.parentConstraint(ctrl, joint, mo=True)
                cmds.scaleConstraint(ctrl, joint, mo=True)
        
        print("✅ Conexiones finalizadas.")
        return True