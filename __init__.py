bl_info = {
    "name": "修改器检测",
    "author": "tuli",
    "version": (1, 0, 0),
    "blender": (4, 5, 3),
    "location": "PROPERTIES > Sidebar > object",
    "description": "选择特定修改器的插件",
    "category": "tuli",
}

import bpy

class ShuJU_cunchu:
    def __init__(self):
        # 计数字典（key=modifier.type，value=计数）
        self.xgq = {
            'SUBSURF':          0,  # 细分曲面
            'NODES':            0,  # 几何节点
            'SOLIDIFY':         0,  # 实体化
            'MIRROR':           0,  # 镜像
            'BEVEL':            0,  # 倒角
            'BOOLEAN':          0,  # 布尔
            'ARRAY':            0,  # 阵列
            'DISPLACE':         0,  # 置换
            'SHRINKWRAP':       0,  # 缩裹
            'SKIN':             0,  # 蒙皮
            'WIREFRAME':        0,  # 线框
            'EDGE_SPLIT':       0,  # 拆边
            'DECIMATE':         0,  # 精简
            'REMESH':           0,  # 重网格
            'SMOOTH':           0,  # 平滑
            'CAST':             0,  # 投射
            'LATTICE':          0,  # 晶格
            'CURVE':            0,  # 曲线
            'SIMPLE_DEFORM':    0,  # 简易形变
            'WEIGHTED_NORMAL':  0,  # 加权法向
        }
        # 物体名列表字典（key=modifier.type + '_obj'）
        self.xgq_obj = {
            'SUBSURF_obj':          [],  # 细分曲面
            'NODES_obj':            [],  # 几何节点
            'SOLIDIFY_obj':         [],  # 实体化
            'MIRROR_obj':           [],  # 镜像
            'BEVEL_obj':            [],  # 倒角
            'BOOLEAN_obj':          [],  # 布尔
            'ARRAY_obj':            [],  # 阵列
            'DISPLACE_obj':         [],  # 置换
            'SHRINKWRAP_obj':       [],  # 缩裹
            'SKIN_obj':             [],  # 蒙皮
            'WIREFRAME_obj':        [],  # 线框
            'EDGE_SPLIT_obj':       [],  # 拆边
            'DECIMATE_obj':         [],  # 精简
            'REMESH_obj':           [],  # 重网格
            'SMOOTH_obj':           [],  # 平滑
            'CAST_obj':             [],  # 投射
            'LATTICE_obj':          [],  # 晶格
            'CURVE_obj':            [],  # 曲线
            'SIMPLE_DEFORM_obj':    [],  # 简易形变
            'WEIGHTED_NORMAL_obj':  [],  # 加权法向
        }
        
        self.lx = 0
        
#全局字典
data = ShuJU_cunchu()
    
#创建操作符
class SUN_xiugai(bpy.types.Operator):
    
    bl_idname = "my_operator.xiugai"  # 操作符ID
    bl_label = "无所谓"
    
    def execute(self, context):
        #清空字典
        data.xgq.update((k, 0) for k in data.xgq)
        data.xgq_obj.update((k, []) for k in data.xgq_obj)
        data.lx = 0
        
        #selected_objs = bpy.context.selected_objects
        #all_types = []
                    #选择的物体
        for obj in bpy.context.selected_objects:
            for mod in obj.modifiers:
                t = mod.type
                if t in data.xgq:          # 只处理字典里有的类型
                    data.xgq[t] += 1
                    data.xgq_obj[t + '_obj'].append(obj.name)
                    #data.xgq_obj[t + '_obj'].append(obj)
                    
                    
        bpy.ops.object.select_all(action='DESELECT')
        #for key in data.xgq_obj:
        for name in data.xgq_obj['SUBSURF_obj']:
            bpy.data.objects[name].select_set(True)
            
            
        for i in data.xgq:
            if data.xgq[i] != 0:    
                data.lx += 1
                               
        return {'FINISHED'}
    
#创建操作符
class SUN_xuanzhe(bpy.types.Operator):
    
    bl_idname = "my_operator.xuanzhe"  # 操作符ID
    bl_label = "无所谓1"
    
    def execute(self, context):
        bpy.ops.object.select_all(action='DESELECT')
        #for key in data.xgq_obj:
        for name in data.xgq_obj['SUBSURF_obj']:
            bpy.data.objects[name].select_set(True)
        
        return {'FINISHED'}
    
#创建面板
class OBJECT_PT_custom_panel(bpy.types.Panel):
    
    bl_idname = "OBJECT_PT_custom_panel1"
    bl_label = "修改器"
    bl_space_type = 'PROPERTIES'      # 属性编辑器
    bl_region_type = 'WINDOW'         # 主窗口区域
    bl_context = "object"             # 物体属性上下文

    
    def draw(self, context):
        layout = self.layout
        
        # 显示基本数据
        layout.label(text=f"修改器类型: {data.lx}")

        layout.operator("my_operator.xiugai", text="修改器")
        layout.operator("my_operator.xuanzhe", text="细分物体")
        
        layout.label(text=f"细分修改器: {data.xgq['SUBSURF']}")
        layout.label(text=f"几何节点: {data.xgq['NODES']}")
        
        #layout.label(text=f"细分obj: {data.xgq_obj['SUBSURF_obj']}")
        #layout.label(text=f"几何节点obj: {data.xgq_obj['NODES_obj']}")
        
        
def register():        
    bpy.utils.register_class(SUN_xiugai)
    bpy.utils.register_class(SUN_xuanzhe)
    bpy.utils.register_class(OBJECT_PT_custom_panel)
    
def unregister():
    bpy.utils.unregister_class(SUN_xiugai)
    bpy.utils.unregister_class(SUN_xuanzhe)
    bpy.utils.unregister_class(OBJECT_PT_custom_panel)
    
if __name__ == "__main__":
    register()