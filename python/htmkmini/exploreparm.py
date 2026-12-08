import hou
import os
import subprocess
import sys


def openfolder(folder):
    if 'linux' in sys.platform:
        subprocess.Popen(['xdg-open', folder])
    else:
        os.startfile(folder)

def isimage(filename):
    _, ex = os.path.splitext(filename)
    if ex.lower() in ['.exr', '.jpg', '.hdr', '.png', '.tga', '.tif', '.tiff', '.rat']:
        return True
    return False


def main(kwargs):
    parms = kwargs.get("parms", ())
    for parm in parms:
        val = parm.eval()
        print(val)
        if os.path.isfile(val) or isimage(val):
            dirname = os.path.dirname(val)
            print(dirname)
            hou.ui.setStatusMessage('Folder: %s' % dirname)
            openfolder(dirname)
            return
        openfolder(val)

