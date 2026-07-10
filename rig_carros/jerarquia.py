import maya.cmds as cmds
from carro_rig_utils import NOMBRES_ESTANDAR

class ModuloJerarquia:
    """Maneja la organización final del rig"""
    
    def __init__(self, core):
        self.core = core
    
    def organizar_jerarquia(self):
        print("📁 Organizando jerarquía final...")
        
        rig_grp = NOMBRES_ESTANDAR.get("grupo_rig", "AUTO_RIG")
        if not cmds.objExists(rig_grp): cmds.group(em=True, name=rig_grp)
        
        # Subgrupos
        joints_grp = "JOINTS_SYSTEM"
        ctrls_grp = "CONTROLES_SYSTEM"
        
        if not cmds.objExists(joints_grp): cmds.group(em=True, n=joints_grp, p=rig_grp)
        if not cmds.objExists(ctrls_grp): cmds.group(em=True, n=ctrls_grp, p=rig_grp)
        
        # 1. Mover Joints
        if cmds.objExists("joint_1"): 
            cmds.parent("joint_1", joints_grp)
            cmds.setAttr("joint_1.visibility", 0) # Ocultar cadena deformación
            
        if cmds.objExists("drv_joint_11"): 
            cmds.parent("drv_joint_11", joints_grp)
            # La cadena driver se deja visible u oculta según prefieras (generalmente "Reference")
            cmds.setAttr("drv_joint_11.overrideEnabled", 1)
            cmds.setAttr("drv_joint_11.overrideDisplayType", 2) # Referencia

        # 2. Mover Controles
        # Mover Root Global (mov_11)
        if "mov_11" in self.core.controles:
            try: cmds.parent(self.core.controles["mov_11"]['grp'], ctrls_grp)
            except: pass
            
        # Mover los Grupos de Skin (Cuadrados) que quedaron sueltos en TEMP
        # Los controles de Movimiento ya son hijos del Root Global
        if cmds.objExists("TEMP_CONTROLES_GRP"):
            hijos = cmds.listRelatives("TEMP_CONTROLES_GRP", children=True) or []
            if hijos:
                for h in hijos:
                    try: cmds.parent(h, ctrls_grp)
                    except: pass
            cmds.delete("TEMP_CONTROLES_GRP")

        print("✅ Jerarquía organizada")
        return True