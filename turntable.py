import maya.cmds as cmds


# Create turntable animation
def create_turntable():
    pass

# Create point light
def create_point_light():
    p_light = cmds.pointLight(name="light1")
    intensity = 5
    cmds.setAttr(p_light + ".intensity", intensity)

# Create beveled platform
def create_platform():
    platform = cmds.polyCylinder(name="platform1", height=0.5, radius=3)

# Render window

# Create GUI

create_point_light()
create_platform()