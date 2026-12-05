import maya.cmds as cmds


# Create turntable animation
class TTCamera():

    # user input values
    def __init__(self):
        pass

    def create_turntable(self):
        # gets selected obj
        self.select_obj = cmds.ls(selection=True)
        if not self.select_obj:
            cmds.warning("Select an object to make a turntable for.")

        # makes camera
        self.tt_cam = cmds.camera(name="tt_camera")

        # aims camera at obj
        # create keyframe rotation
        pass

# Create point light

class Light():

    def __init__(self):
        self.intensity = 5

    def create_point_light(self):
        self.p_light = cmds.pointLight(name="light1")
        cmds.setAttr(f"{self.p_light}.intensity", self.intensity)

# Create beveled platform

class Platform():

    def __init__(self):
        self.height = 0.5
        self.radius = 3
        if cmds.objExists("platform"):
            cmds.delete("platform")

    def create_platform(self):
        self.platform = cmds.polyCylinder(name="platform", height=self.height, 
                                          radius=self.radius, sx=64, sy=4, sz=1)
        cmds.move(self.height/2, y=True)
        cmds.polyBevel('platform.e[256:320]', segments= 3, offset=0.1)
    

# Render window


#create_point_light()
#create_platform()