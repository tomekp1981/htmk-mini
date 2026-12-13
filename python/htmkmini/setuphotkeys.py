"""menu: Setup hotkeys
"""

import hou


def main():
    # add hotkeys
    # hou.hotkeys.addAssignment("h.pane", "h.py.tmk_ctrlspacemenu", "ctrl+space")
    # hou.hotkeys.addAssignment("h.pane", "h.py.tmk_hdmenu", "alt+q")
    hou.hotkeys.addAssignment("h.pane", "h.py.tmk_parmeditor", "ctrl+alt+a")
    hou.hotkeys.addAssignment("h.pane", "h.py.tmk_outliner", "ctrl+q")
    # hou.hotkeys.addAssignment("h.pane.wsheet", "h.py.tmk_quickmark", "ctrl+alt+1")
    # hou.hotkeys.addAssignment("h.pane.gview",  "h.py.tmk_quickmark", "ctrl+alt+1")
    # hou.hotkeys.addAssignment("h.pane.wsheet", "h.py.tmk_quickjump", "1")
    # hou.hotkeys.addAssignment("h.pane.wsheet", "h.py.tmk_quickdisplay", "2")
    # hou.hotkeys.addAssignment("h.pane.wsheet", "h.py.tmk_quickdisplayjump", "shift+2")
    # hou.hotkeys.addAssignment("h.pane.wsheet", "h.py.tmk_quicktemplate", "3")
    # hou.hotkeys.addAssignment("h.pane.wsheet", "h.py.tmk_quicktemplatejump", "shift+3")
    hou.hotkeys.addAssignment("h.pane.wsheet", "h.py.tmk_togglemanual", "shift+q")
    # hou.hotkeys.addAssignment("h.pane.wsheet", "h.tmk_cycleupdatemode", "shift+d")
    # hou.hotkeys.addAssignment("h.pane.gview.state.lop", "h.py.tmk_togglepauserenderer", "shift+d")
    # hou.hotkeys.addAssignment("h.pane.gview.lop", "h.py.tmk_togglepauserenderer", "shift+d")
    # hou.hotkeys.addAssignment("h.pane.gview.lop", "h.py.tmk_restartrenderer", "shift+e")
    if hou.applicationVersion()[0] == 22:
        hou.hotkeys.addAssignment("h.pane.gview.lop", "h.pane.gview.lop.pause_resume_render", "shift+d")
        hou.hotkeys.addAssignment("h.pane.gview.lop", "h.pane.gview.lop.restart_render", "shift+e")
    # hou.hotkeys.addAssignment("h.pane.gview", "h.py.tmk_quickjump", "ctrl+shift+1")
    # hou.hotkeys.addAssignment("h.pane.gview", "h.py.tmk_shadingmodemenu", "alt+w")
    hou.hotkeys.addAssignment("h.pane.gview", "h.py.tmk_infoframe", "alt+z")
    hou.hotkeys.addAssignment("h.pane.wsheet", "h.py.tmk_infoframe", "alt+z")
    # hou.hotkeys.addAssignment("h.pane.chlist", "h.py.tmk.parmeditmultiline", "alt+shift+e")
    # hou.hotkeys.addAssignment("h.pane.chlist", "h.py.tmk.parmeditmultiline", "alt+ctrl+e")
    hou.hotkeys.saveOverrides()


def dev():
    main()
