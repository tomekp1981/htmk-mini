import hou


# enabling manual mode on scene open
if hou.isUIAvailable():
    hou.ui.setUpdateMode(hou.updateMode.Manual)
