from typing import cast

import bpy

from .properties import RETROKIT_PG_settings


class RETROKIT_PT_main(bpy.types.Panel):
    bl_label = "RetroKit"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "RetroKit"

    def draw(self, context: bpy.types.Context) -> None:
        layout = self.layout
        assert layout is not None

        props = cast(
            RETROKIT_PG_settings,
            context.scene.retrokit,  # pyright: ignore[reportAttributeAccessIssue, reportUnknownMemberType]
        )

        ui_props = cast("bpy.types.AnyType", props)

        layout.prop(ui_props, "texel_density")
        layout.separator()
        layout.prop(ui_props, "min_resolution")
        layout.prop(ui_props, "max_resolution")
