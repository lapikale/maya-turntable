import maya.cmds as cmds


# Create turntable animation
class TTCamera():

    # user input values
    def __init__(self):
        self.focal_len = 50
        self.height = 3
        self.distance = 15
    
    def create_turntable(self):
        # gets selected obj
        self.select_obj = cmds.ls(selection=True)
        if not self.select_obj:
            cmds.warning("Select an object to make a turntable for.")
        
        # makes camera    
        self.tt_cam_transform, self.tt_cam_shape = cmds.camera(name="tt_camera")
        self.tt_grp = cmds.group(self.tt_cam_transform, name="tt_grp")
        cmds.setAttr(f"{self.tt_cam_shape}.focalLength", self.focal_len)

        # aims camera at obj
        self.bbox = cmds.exactWorldBoundingBox(self.select_obj)
        self.bbox_x = (self.bbox[0]+self.bbox[3]/2)
        self.bbox_y = (self.bbox[1]+self.bbox[4]/2)
        self.bbox_z = (self.bbox[2]+self.bbox[5]/2)
        cmds.xform(self.tt_grp, worldSpace=True, translation=(self.bbox_x, 
                                                              self.bbox_y, 
                                                              self.bbox_z))
        cmds.setAttr(f"{self.tt_cam_transform}.translate", 0, self.height, 
                     self.distance)

        # create keyframe rotation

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