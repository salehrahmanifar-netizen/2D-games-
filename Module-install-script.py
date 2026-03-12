import subprocess
import sys
from pip import _internal

def install(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

install("pygame")

#List of all packages installed on your machine
List_of_moduals = _internal.main(['list'])
