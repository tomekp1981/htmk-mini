"""menu: Set light group
"""

import hou

try:
    from PySide6.QtCore import *
    from PySide6.QtGui import *
    from PySide6.QtWidgets import *
except Exception as e:
    from PySide2.QtCore import *
    from PySide2.QtGui import *
    from PySide2.QtWidgets import *


def tocamelcase(msg):
    tokens = msg.replace('_', ' ').split(' ')
    if len(tokens) == 1:
        return msg
    res = tokens.pop(0)
    for t in tokens:
        res += t[0].upper()
        res += t[1:].lower()
    return res


def tounderscores(msg):
    return msg.replace(' ', '_')


class MyMenu(QDialog):
    def __init__(self, parent) -> None:
        super(MyMenu, self).__init__(parent)
        self.mainlayout = QVBoxLayout()
        self.refresh = QPushButton('Refresh')
        self.textfield = QComboBox()
        self.textfield.setEditable(True)
        self.setlg = QPushButton('Set light group')
        self.refresh.clicked.connect(self.collecttags)
        self.setlg.clicked.connect(self.setlightgroup)
        self.getfromsel = QPushButton('<<')
        self.getfromsel.clicked.connect(self.gettagfromselection)
        layout = QHBoxLayout()
        layout.addWidget(self.textfield)
        layout.addWidget(self.getfromsel)
        self.mainlayout.addWidget(self.refresh)
        self.mainlayout.addLayout(layout)
        self.mainlayout.addWidget(self.setlg)
        self.setLayout(self.mainlayout)
        self.tags = []
        self.collecttags()
        self.resize(300, 80)
        self.setWindowTitle('Set light group (Karma, Arnold)')

    def gettagfromselection(self):
        selectedlights = [ i for i in hou.selectedNodes() if 'light' in i.type().name().lower() ]
        if not selectedlights:
            return
        i = selectedlights[0]
        try:
            tag = i.parm('xn__inputskarmalightlpetag_wcbff').eval()
            if tag and tag != '':
                self.textfield.setCurrentText(tag)
                return
        except Exception as e:
            print(e)

        try:
            tag = i.parm('xn__primvarsarnoldaov_t3ag').eval()
            self.textfield.setCurrentText(tag)
        except Exception as e:
            print(e)

    def setlightgroup(self):
        tag = tounderscores(self.textfield.currentText())
        for light in [ i for i in hou.selectedNodes() if 'light' in i.type().name().lower() ]:
            light.parm('xn__inputskarmalightlpetag_control_xpbff').set('set')
            light.parm('xn__inputskarmalightlpetag_wcbff').set(tag)

            try:
                light.parm('arnoldaov_control').set('set')
                light.parm('xn__primvarsarnoldaov_t3ag').set(tag)
            except Exception as e:
                pass
        self.collecttags()

    def collecttags(self):
        lights = [ i for i in hou.node('/stage').allSubChildren() if 'light' in i.type().name().lower() ]
        tags = []
        for i in lights:
            try:
                tag = i.parm('xn__inputskarmalightlpetag_wcbff').eval()
                if tag != '' and tag not in tags:
                    tags.append(tag)
            except Exception as e:
                print(e)

            try:
                tag = i.parm('xn__primvarsarnoldaov_t3ag').eval()
                if tag != '' and tag not in tags:
                    tags.append(tag)
            except Exception as e:
                print(e)

        for t in self.tags:
            if t not in tags:
                tags.append(t)

        tags.sort()
        self.tags = tags
        self.textfield.clear()
        for t in tags:
            self.textfield.addItem(t)
        self.gettagfromselection()


def dev():
    main()


def main():
    # print('Key pressed')
    par = hou.ui.mainQtWindow()
    window = MyMenu(parent=par)
    window.show()
