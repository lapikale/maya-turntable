import importlib

from PySide6 import QtWidgets, QtCore
from shiboken6 import wrapInstance

import maya.OpenMayaUI as omui

import turntable
importlib.reload(trailgen)


def get_main_maya_win():
    main_win = omui.MQtUtil.mainWindow()
    return wrapInstance(int(main_win), QtWidgets.QWidget)


# Create GUI
class TurntableGUI(QtWidgets.QtWidget):

    def __init__(self):
        super().__init__(parent=get_main_maya_win())
        self.setWindowTitle("Turntable")
        self.setWindowFlag(QtCore.Qt.WindowType.Tool)
        self.create_layout()

    def create_layout(self):
        self.main_lay = QtWidgets.QVBoxLayout(self)
        self.grp_boxes = QtWidgets.QGroupBox()