import hou


if hou.isUIAvailable():
    hou.ui.setUpdateMode(hou.updateMode.Manual)
    # hou.hscript('autosave on')
