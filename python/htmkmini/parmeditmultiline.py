import hou


def main(kwargs):
    parms = kwargs.get("parms", ())
    for parm in parms:
        val = parm.eval()
        if isinstance(val, str):
            if kwargs['ctrlclick']:
                newval = ' '.join(val.split('\n'))
            else:
                newval = '\n'.join(val.split(' '))
            parm.set(newval)
            hou.ui.openParameterExpressionEditor(parm)

