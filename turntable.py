import maya.cmds as cmds


# Create turntable animation
def create_turntable():
    pass

# Create point light
def create_point_light():
    p_light = cmds.pointLight(name="light1")
    intensity = 5
    cmds.setAttr(f"{p_light}.intensity", intensity)

# Create beveled platform
def create_platform():
    p_height = 0.5
    platform = cmds.polyCylinder(name="platform", height=p_height, radius=3, 
                                 sx=64, sy=4, sz=1)
    cmds.move(p_height/2, y=True)
    cmds.polyBevel('platform.e[256:320]', segments= 3, offset=0.1)
    

# Render window

# Create GUI

create_point_light()
create_platform()