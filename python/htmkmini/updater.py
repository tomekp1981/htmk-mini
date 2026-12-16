#!/usr/bin/env python

import os


def main():
    htmkminidir = os.environ.get('HTMKMINI', '')
    if not htmkminidir:
        print('Update failed')
        return
    os.chdir(htmkminidir)
    print('Current dir:', htmkminidir)
    print('Updating...', end='')
    os.system('git pull')
    print('  [ DONE ]')


if __name__ == '__main__':
    main()
