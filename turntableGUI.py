import importlib

from PySide6 import QtWidgets, QtCore
from shiboken6 import wrapInstance

import maya.OpenMayaUI as omui

import turntable
importlib.reload(turntable)
from turntable import Light
from turntable import Platform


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
        #self.light_box = QtWidgets.QGroupBox("Light")
        #self.platform_box = QtWidgets.QGroupBox("Platform")
        #self.main_lay.addWidget(self.light_box)
        #self.main_lay.addWidget(self.platform_box)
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
        #self.create_connections()

    def create_layout(self):
        self.main_lay = QtWidgets.QVBoxLayout()
        self.create_btn = QtWidgets.QPushButton("Create Light")
        self.main_lay.addWidget(self.create_btn)
        self.setLayout(self.main_lay)


class PlatformGUI(QtWidgets.QWidget):

    def __init__(self):
        super().__init__()
        self.platform_gen = Platform()
        self.create_layout()
        #self.create_connections()

    def create_layout(self):
        self.main_lay = QtWidgets.QVBoxLayout()
        self.create_btn = QtWidgets.QPushButton("Create Platform")
        self.main_lay.addWidget(self.create_btn)
        self.setLayout(self.main_lay)