import bpy

from .ui import RETROKIT_PT_main


def register() -> None:
    bpy.utils.register_class(RETROKIT_PT_main)


def unregister() -> None:
    bpy.utils.unregister_class(RETROKIT_PT_main)
