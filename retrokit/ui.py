import bpy


class RETROKIT_PT_main(bpy.types.Panel):
    bl_label = "RetroKit"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "RetroKit"

    def draw(self, context: bpy.types.Context) -> None:
        layout = self.layout
        assert layout != None

        layout.label(text="RetroKit Label")
