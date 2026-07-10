import maya.cmds as cmds

class ModuloSkinning:
    """Maneja el skinning de la geometría"""
    
    def __init__(self, core):
        self.core = core
    
    def aplicar_skinning(self, chasis, ruedas, ejes):
        print("🎨 Aplicando skinning (Sin Techo)...")
        
        try:
            # 1. Skinning base
            skin_cluster = self._skin_chasis(chasis)
            self._skin_ruedas(ruedas)
            self._skin_ejes(ejes)
            
            if skin_cluster:
                # 4. AJUSTES DE PESOS RÍGIDOS
                
                # --- A. FRENTE RÍGIDO (JOINT 2) ---
                self._aplicar_influencia_joint_2(skin_cluster, chasis)

                # --- B. ATRÁS RÍGIDO (JOINT 4) ---
                self._aplicar_influencia_joint_4(skin_cluster, chasis)
                
                # NOTA: Se eliminó la influencia del Joint 10 (Techo)
            
            print("✅ Skinning aplicado correctamente")
            return True
            
        except Exception as e:
            print(f"❌ Error aplicando skinning: {e}")
            return False
    
    def _skin_chasis(self, chasis):
        if not (chasis and cmds.objExists(chasis)): return None
        # Buscar joints disponibles. Como el 10 no se creó, el rango buscará hasta el 9 o saltará si no existe.
        joints_skin = [f"joint_{i}" for i in range(1, 11) if cmds.objExists(f"joint_{i}")]
        
        cmds.select(joints_skin + [chasis], r=True)
        skin_cluster = cmds.skinCluster(toSelectedBones=True, name=f"{chasis}_skinCluster", maximumInfluences=3)[0]
        return skin_cluster

    def _aplicar_influencia_joint_2(self, skin_cluster, chasis):
        if not cmds.objExists("joint_2"): return
        print("🎯 Ajustando vértices DELANTEROS (Joint 2)...")
        
        listas_vtx = [range(0, 4), range(8, 14), range(20, 24), range(28, 32)]
        
        for r in listas_vtx:
            for v in r:
                try:
                    cmds.skinPercent(skin_cluster, f"{chasis}.vtx[{v}]", transformValue=[("joint_2", 1.0)])
                except: pass
        print("✅ Frente rígido aplicado.")

    def _aplicar_influencia_joint_4(self, skin_cluster, chasis):
        if not cmds.objExists("joint_4"): return
        print("🎯 Ajustando vértices TRASEROS (Joint 4)...")
        
        listas_vtx = [range(4, 8), range(14, 20), range(24, 28), range(32, 36)]
        
        for r in listas_vtx:
            for v in r:
                try:
                    cmds.skinPercent(skin_cluster, f"{chasis}.vtx[{v}]", transformValue=[("joint_4", 1.0)])
                except: pass
        print("✅ Atrás rígido aplicado.")

    def _skin_ruedas(self, ruedas):
        rueda_joint_map = {
            "rueda_delantera_der": "joint_6", "rueda_delantera_izq": "joint_7", 
            "rueda_trasera_izq": "joint_8", "rueda_trasera_der": "joint_9"
        }
        for r in ruedas:
            for n, j in rueda_joint_map.items():
                if n in r.lower() and cmds.objExists(j):
                    cmds.select([j, r], r=True)
                    cmds.skinCluster(toSelectedBones=True, name=f"{r}_skinCluster")

    def _skin_ejes(self, ejes):
        eje_config = {
            "delantero": ["joint_2", "joint_6", "joint_7"],
            "trasero": ["joint_4", "joint_8", "joint_9"]
        }
        for e in ejes:
            target = eje_config["delantero"] if "delantero" in e.lower() else eje_config["trasero"]
            valid = [j for j in target if cmds.objExists(j)]
            if valid:
                cmds.select(valid + [e], r=True)
                cmds.skinCluster(toSelectedBones=True, name=f"{e}_skinCluster")