import importlib

from PySide6 import QtWidgets, QtCore
from shiboken6 import wrapInstance

import maya.cmds as cmds
import maya.OpenMayaUI as omui

import turntable
importlib.reload(turntable)
from turntable import Light
from turntable import Platform
from turntable import Turntable


def get_main_maya_win():
    main_win = omui.MQtUtil.mainWindow()
    return wrapInstance(int(main_win), QtWidgets.QWidget)


# Create GUI
class TurntableGUI(QtWidgets.QWidget):

    def __init__(self):
        super().__init__(parent=get_main_maya_win())
        self.setWindowTitle("Turntable")
        self.setWindowFlag(QtCore.Qt.WindowType.Tool)
        self.create_layout()

    def create_layout(self):
        self.main_lay = QtWidgets.QVBoxLayout(self)
        self.tabs = QtWidgets.QTabWidget()
        self.light_tab = LightGUI()
        self.platform_tab = PlatformGUI()

        self.tabs.addTab(self.light_tab, "Add Light")
        self.tabs.addTab(self.platform_tab, "Add Platform")

        self.main_lay.addWidget(self.tabs)


class LightGUI(QtWidgets.QWidget):

    def __init__(self):
        super().__init__()
        self.light_gen = Light()
        self.create_layout()
        self.create_connections()

    def create_layout(self):
        self.main_lay = QtWidgets.QVBoxLayout()
        self._form_ui()
        self.create_btn = QtWidgets.QPushButton("Create Light")
        self.main_lay.addWidget(self.create_btn)
        self.setLayout(self.main_lay)

    def _form_ui(self):
        self.form_lay = QtWidgets.QFormLayout()
        self.light_edit()
        self.main_lay.addLayout(self.form_lay)

    def light_edit(self):
        self.light_intensity_dspnbx = QtWidgets.QDoubleSpinBox()
        self.light_intensity_dspnbx.setValue(5)
        self.form_lay.addRow("Intensity", self.light_intensity_dspnbx)

    def create_connections(self):
        self.create_btn.clicked.connect(self.create)

    @QtCore.Slot()
    def create(self):
        self.light_gen.intensity = self.light_intensity_dspnbx.value()
        self.light_gen.create_point_light()


class PlatformGUI(QtWidgets.QWidget):

    def __init__(self):
        super().__init__()
        self.platform_gen = Platform()
        self.create_layout()
        self.create_connections()

    def create_layout(self):
        self.main_lay = QtWidgets.QVBoxLayout()
        self._form_ui()
        self.create_btn = QtWidgets.QPushButton("Create Platform")
        self.main_lay.addWidget(self.create_btn)
        self.setLayout(self.main_lay)

    def _form_ui(self):
            self.form_lay = QtWidgets.QFormLayout()
            self.platform_edit()
            self.main_lay.addLayout(self.form_lay)
    
    def platform_edit(self):
        self.platform_h_dspnbx = QtWidgets.QDoubleSpinBox()
        self.platform_r_dspnbx = QtWidgets.QDoubleSpinBox()
        self.platform_h_dspnbx.setValue(0.5)
        self.platform_r_dspnbx.setValue(3)
        self.form_lay.addRow("Height", self.platform_h_dspnbx)
        self.form_lay.addRow("Radius", self.platform_r_dspnbx)
    
    def create_connections(self):
        self.create_btn.clicked.connect(self.create)
    
    @QtCore.Slot()
    def create(self):
        self.platform_gen.height = self.platform_h_dspnbx.value()
        self.platform_gen.radius = self.platform_r_dspnbx.value()
        self.platform_gen.create_platform()


class TTCameraGUI():

    def __init__(self):
        super().__init__()
        self.tt_cam_gen = Turntable()
        self.create_layout()
        self.create_connections()

    def create_layout(self):
        self.main_lay = QtWidgets.QVBoxLayout()
        self._form_ui()
        self.create_btn = QtWidgets.QPushButton("Create Turntable")
        self.main_lay.addWidget(self.create_btn)
        self.setLayout(self.main_lay)
        # group boxes for cam and anim edits

    def _form_ui(self):
        self.form_lay = QtWidgets.QFormLayout()
        self.tt_cam_edit()
        self.main_lay.addLayout(self.form_lay)

    def tt_cam_edit(self):
        # camera edit
        self.cam_h_dspnbx = QtWidgets.QDoubleSpinBox()
        self.cam_d_dspnbox = QtWidgets.QDoubleSpinBox()
        # animation edit


    def create_connections(self):
        self.create_btn.clicked.connect(self.create)

    @QtCore.Slot()
    def create(self):
        pass