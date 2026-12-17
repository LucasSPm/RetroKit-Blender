from typing import TYPE_CHECKING

import bpy


class RETROKIT_PG_settings(bpy.types.PropertyGroup):
    if TYPE_CHECKING:
        texel_density: float
        min_resolution: int
        max_resolution: int
    else:
        texel_density: bpy.props.FloatProperty(
            name="Texel Density",
            description="Target texture density in pixels per meter",
            min=1,
            soft_min=8.0,
            default=64.0,
            soft_max=512.0,
            max=4096,
        )
        min_resolution: bpy.props.IntProperty(
            name="Min Resolution",
            description="Minimum texture resolution in pixels",
            min=1,
            soft_min=8,
            default=32,
            soft_max=2048,
            max=8192,
        )
        max_resolution: bpy.props.IntProperty(
            name="Max Resolution",
            description="Maximum texture resolution in pixels",
            min=1,
            soft_min=8,
            default=512,
            soft_max=2048,
            max=8192,
        )
