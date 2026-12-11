import os
from ayon_core.pipeline import (
    registered_host,
    get_current_context,
    anatomy,
)
from ayon_core.pipeline.workfile import (
    get_workfile_template_key_from_context,
    get_last_workfile_with_version,
)
from ayon_core.lib import get_version_from_path
import re


def getnextfilename(filename):
    basename, ex = os.path.splitext(filename)
    tokens = basename.split('/')
    newtokens = []
    num = re.search(r'_v[0-9]+', basename)
    if num:
        verstring = num.group()
        version = int(verstring[2:]) + 1
        newnum = '_v%0' + str(len(verstring) - 2) + 'd'
        newnum = newnum % version
        for token in tokens:
            newtokens.append(re.sub(num.group(), newnum, token))

        return('/'.join(newtokens) + ex)

    return None


def save_next_workfile_version():
    host = registered_host()
    context = get_current_context()

    project_name = context["project_name"]
    folder_path = context["folder_path"]
    task_name = context["task_name"]

    current_file = host.get_current_workfile()
    workdir = os.path.dirname(current_file)
    extensions = host.get_workfile_extensions()

    filename = getnextfilename(current_file)
    if filename:
        print('Saving workfile:', filename)
        host.save_workfile(filename)


def main():
    save_next_workfile_version()
