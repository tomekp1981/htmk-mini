import hou
import os
import subprocess
import platform


def openfolder(folder):
    if 'linux' in sys.platform:
        subprocess.Popen(['xdg-open', folder])
    else:
        os.startfile(folder)


def main(kwargs):
    parms = kwargs.get("parms", ())
    if not parms:
        return
    val = parms[0].eval()
    if os.path.isfile(val):
        dirname = os.path.dirname(val)
        hou.ui.setStatusMessage('Folder: %s' % dirname)
        openfolder(dirname)
        return
    openfolder(val)

