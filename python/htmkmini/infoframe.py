"""menu: Info frame
"""

import hou
import os

try:
    from PySide6.QtCore import *
    from PySide6.QtGui import *
    from PySide6.QtWidgets import *
except Exception as e:
    from PySide2.QtCore import *
    from PySide2.QtGui import *
    from PySide2.QtWidgets import *


class MyMenu(QDialog):
    def __init__(self, parent) -> None:
        super(MyMenu, self).__init__(parent)
        self.mainlayout = QVBoxLayout()
        # self.label = QLabel('Selection info')
        self.textfield = QPlainTextEdit()
        self.textfield.setReadOnly(True)
        self.textfield.setHidden(True)
        # self.mainlayout.addWidget(self.label)
        self.boldfont = QFont()
        self.boldfont.setBold(True)
        self.label = QLabel('Info')
        self.grid = QGridLayout()
        self.grid.setColumnMinimumWidth(1, 100)
        self.mainlayout.addWidget(self.label)
        self.mainlayout.addLayout(self.grid)
        self.mainlayout.addWidget(self.textfield)
        self.setLayout(self.mainlayout)
        self.setWindowFlags(Qt.Popup | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_DeleteOnClose)
        self.setAttribute(Qt.WA_QuitOnClose)
        # self.setAttribute(Qt.WA_TranslucentBackground)
        self.process()
        self.move(QCursor().pos())

    def keyReleaseEvent(self, event: QKeyEvent):
        if not event.isAutoRepeat():  # Ignore OS auto-repeat events
            # self.pressed_keys.discard(event.key())
            # print("Released")
            self.accept()
            # print(f"Keys currently pressed: {self.pressed_keys}")
        super().keyReleaseEvent(event)

    def changeEvent(self, event):
        if event.type() == QEvent.ActivationChange:
            if not self.isActiveWindow():
                self.reject()

    def getcontext(self):
        tab = hou.ui.paneTabUnderCursor()
        node = tab.currentNode()
        typ = node.parent().childTypeCategory().typeName()
        tabtype = tab.type().name()
        print(node, typ, tabtype)

    def ismouseovernode(self, node, mousepos):
        w, h = node.size()
        x, y = node.position()
        if mousepos[0] < x or mousepos[1] < y:
            return False
        if mousepos[0] - x < w and mousepos[1] - y < h:
            return True
        return False

    def findnodeundercursor(self, tab):
        mousepos = tab.cursorPosition()
        for node in tab.pwd().children():
            if self.ismouseovernode(node, mousepos):
                return node
        return False

    def vlightinfo(self, stage, nodename):
        prim = stage.GetPrimAtPath(nodename)
        if not prim:
            return
        self.label.setText('Light info')
        ktag = '<not set>'
        atag = '<not set>'
        p = prim.GetProperty('inputs:karma:light:lpetag')
        if p:
            ktag = p.Get()
        p = prim.GetProperty('primvars:arnold:aov')
        if p:
            atag = p.Get()

        row = 0
        primtype = prim.GetTypeName()
        if 'dome' in primtype.lower():
            file = str(stage.GetObjectAtPath(nodename + ".inputs:texture:file").Get().path)
            if file:
                lbl = QLabel('Texture')
                tag = QLabel(os.path.basename(file))
                btn = QToolButton()
                btn.setText('View')
                self.grid.addWidget(lbl, row, 0)
                self.grid.addWidget(tag, row, 1)
                self.grid.addWidget(btn, row, 2)
                row += 1

        lbl = QLabel('Karma tag:  ')
        tag = QLabel(ktag)
        # btn = QToolButton()
        # btn.setText('Copy')
        self.grid.addWidget(lbl, row, 0)
        self.grid.addWidget(tag, row, 1)
        # self.grid.addWidget(btn, row, 2)
        row += 1

        lbl = QLabel('Arnold tag: ')
        tag = QLabel(atag)
        # btn = QToolButton()
        # btn.setText('Copy')
        self.grid.addWidget(lbl, row, 0)
        self.grid.addWidget(tag, row, 1)
        # self.grid.addWidget(btn, row, 2)
        row += 1

    def pruneinfo(self, nodeunder):
        self.label.setText('Prune info')
        self.label.setFont(self.boldfont)

        prims = nodeunder.parm('primpattern1').eval()
        prims = '\n'.join(prims.split(' '))

        lbl = QLabel('Primitives:')
        lbl.setFont(self.boldfont)
        self.grid.addWidget(lbl, 0, 0)
        self.textfield.setVisible(True)
        self.textfield.setPlainText(prims)


    def lightinfo(self, nodeunder, nodeundertype):
        self.label.setText('Light info')
        self.label.setFont(self.boldfont)
        row = 0
        if 'dome' in nodeundertype:
            file = nodeunder.parm('xn__inputstexturefile_r3ah').eval()
            if file:
                lbl = QLabel('Texture:  ')
                tag = QLabel(os.path.basename(file))
                tag.setFont(self.boldfont)
                btn = QToolButton()
                btn.setText('View')
                self.grid.addWidget(lbl, row, 0)
                self.grid.addWidget(tag, row, 1)
                self.grid.addWidget(btn, row, 2)
                row += 1

        ktag, atag = self.gettagsfromnode(nodeunder)

        lbl = QLabel('Karma tag:  ')
        tag = QLabel(ktag)
        tag.setFont(self.boldfont)
        # btn = QToolButton()
        # btn.setText('Copy')
        self.grid.addWidget(lbl, row, 0)
        self.grid.addWidget(tag, row, 1)
        # self.grid.addWidget(btn, row, 2)
        row += 1

        lbl = QLabel('Arnold tag:  ')
        tag = QLabel(atag)
        tag.setFont(self.boldfont)
        # btn = QToolButton()
        # btn.setText('Copy')
        self.grid.addWidget(lbl, row, 0)
        self.grid.addWidget(tag, row, 1)
        # self.grid.addWidget(btn, row, 2)
        row += 1

    def process(self):
        # self.getcontext()
        tab = hou.ui.paneTabUnderCursor()
        node = tab.currentNode()
        typ = node.parent().childTypeCategory().typeName()
        tabtype = tab.type().name()
        if typ == 'LOP':
            if tabtype == 'SceneViewer':
                geoselection = tab.currentSceneGraphSelection()
                if geoselection:
                    stage = node.stage()
                    nodename = geoselection[0]
                    prim = stage.GetPrimAtPath(nodename)
                    if prim:
                        primtype = prim.GetTypeName()
                        if 'light' in primtype.lower():
                            self.vlightinfo(stage, nodename)

            elif tabtype == 'NetworkEditor':
                # get node under cursor
                nodeunder = self.findnodeundercursor(tab)

                if nodeunder:
                    nodeundertype = nodeunder.type().name()
                    if 'light' in nodeundertype:
                        self.lightinfo(nodeunder, nodeundertype)
                    elif nodeundertype == 'prune':
                        self.pruneinfo(nodeunder)

            # get material:binding relationship, then targets
        else:
            if tabtype == 'SceneViewer':
                geoselection = tab.currentGeometrySelection()
                # get path, name attributes
                # print(geoselection.geometryType())
                if geoselection.geometryType() == hou.geometryType.Primitives:
                    geo = node.geometry()
                    attribs = [i.name() for i in geo.primAttribs()]
                    selections = geoselection.selectionStrings()
                    # extract single prim
                    blocks = selections[0].split(' ')
                    primnum = int(blocks[0].split('-')[0])
                    prim = geo.prim(primnum)
                    self.textfield.setVisible(True)
                    if 'name' in attribs:
                        line = 'name:  ' + prim.attribValue('name') + '\n'
                        self.textfield.appendPlainText(line)
                    if 'path' in attribs:
                        line = 'name:  ' + prim.attribValue('path') + '\n'
                        self.textfield.appendPlainText(line)
                    if 'shop_materialpath' in attribs:
                        line = 'shop_materialpath:  ' + prim.attribValue('shop_materialpath') + '\n'
                        self.textfield.appendPlainText(line)

    def gettagsfromnode(self, node):
        karmatag = ''
        arnoldtag = ''

        try:
            karmatag = node.parm('xn__inputskarmalightlpetag_wcbff').eval()
        except Exception as e:
            print(e)

        try:
            arnoldtag = node.parm('xn__primvarsarnoldaov_t3ag').eval()
        except Exception as e:
            print(e)

        return (karmatag, arnoldtag)


def main():
    # print('Key pressed')
    par = hou.ui.mainQtWindow()
    window = MyMenu(parent=par)
    window.show()


def dev():
    main()
