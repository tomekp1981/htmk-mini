import hou

print('HTMK Mini - UI Ready script')

# print('HTMK Mini - Enabling auto-save')
# hou.hscript('autosave on')

print('HTMK Mini - Hotkeys setup')

try:
    import htmkmini.setuphotkeys
    htmkmini.setuphotkeys.main()
except Exception as e:
    print(e)

