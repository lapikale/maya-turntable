import maya.cmds as cmds


class Turntable():

    def __init__(self):
        self.focal_len = 50
        self.height = 3
        self.distance = 15
        self.total_frames = 100
        self.clockwise = True
    
    def create_tt_camera(self):
        self.select_obj = cmds.ls(selection=True)
        if not self.select_obj:
            cmds.warning("Select an object to make a turntable for.")
           
        self.tt_cam_transform, self.tt_cam_shape = cmds.camera(name="tt_camera")
        self.tt_grp = cmds.group(self.tt_cam_transform, name="tt_grp")
        cmds.setAttr(f"{self.tt_cam_shape}.focalLength", self.focal_len)
        if cmds.objExists("tt_grp"):
            cmds.delete("tt_grp")

        self.bbox = cmds.exactWorldBoundingBox(self.select_obj)
        self.bbox_x = (self.bbox[0]+self.bbox[3]/2)
        self.bbox_y = (self.bbox[1]+self.bbox[4]/2)
        self.bbox_z = (self.bbox[2]+self.bbox[5]/2)
        cmds.xform(self.tt_grp, worldSpace=True, translation=(self.bbox_x, 
                                                              self.bbox_y, 
                                                              self.bbox_z))
        cmds.setAttr(f"{self.tt_cam_transform}.translate", 0, self.height, 
                     self.distance)

        self.aim_obj = cmds.spaceLocator(name="tt_aim_obj") [0]
        cmds.xform(self.aim_obj, worldSpace=True, translation=(self.bbox_x, 
                                                               self.bbox_y, 
                                                               self.bbox_z))
        cmds.parent(self.aim_obj, self.tt_grp)
        self.aim_const = cmds.aimConstraint(self.aim_obj, self.tt_cam_transform, 
                                                 aimVector=(0,0,-1), upVector=(0,1,0),
                                                 worldUpType="vector") [0]
        cmds.delete(self.aim_const)

    def create_tt_animation(self):
        self.start_frame = 1
        self.end_frame = self.total_frames
        cmds.playbackOptions(minTime=self.start_frame, maxTime=self.end_frame)
        self.rot_dir = -360 if self.clockwise else 360
        cmds.setKeyframe(self.tt_grp, attribute="rotateY", time=self.start_frame,
                         value=0)
        cmds.setKeyframe(self.tt_grp, attribute="rotateY", time=self.end_frame, 
                         value=self.rot_dir)
        cmds.keyTangent(self.tt_grp, attribute="rotateY", inTangentType="linear",
                        outTangentType="linear")


class Light():

    def __init__(self):
        self.intensity = 5

    def create_point_light(self):
        self.p_light = cmds.pointLight(name="light1")
        cmds.setAttr(f"{self.p_light}.intensity", self.intensity)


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
