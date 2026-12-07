"""menu: Outliner - open floating window
"""

import hou


def openscenegraph():
    tabs = [ tab for tab in hou.ui.floatingPaneTabs() if tab.type() ==  hou.paneTabType.DetailsView ]
    if tabs:
        hou.ui.setStatusMessage('Outliner already opened.', hou.severityType.ImportantMessage)
        window = tabs[0].pane().qtParentWindow()
        if window.isMaximized():
            window.showMaximized()
            return
        window.showNormal()
        return
    panel = hou.ui.curDesktop().createFloatingPanel(hou.paneTabType.DetailsView)
    panel.setName('Outliner')
    tab = panel.paneTabs()[0]
    tab.setPin(False)


def main():
    openscenegraph()
