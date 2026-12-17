import bpy

from .properties import RETROKIT_PG_settings
from .ui import RETROKIT_PT_main


def register() -> None:
    bpy.utils.register_class(RETROKIT_PG_settings)
    bpy.types.Scene.retrokit = bpy.props.PointerProperty(type=RETROKIT_PG_settings)  # pyright: ignore[reportAttributeAccessIssue]
    bpy.utils.register_class(RETROKIT_PT_main)


def unregister() -> None:
    bpy.utils.unregister_class(RETROKIT_PT_main)
    del bpy.types.Scene.retrokit  # pyright: ignore[reportAttributeAccessIssue]
    bpy.utils.unregister_class(RETROKIT_PG_settings)
