from pathlib import Path
import sys
RUNTIME=Path(__file__).resolve().parent
ROOT=RUNTIME.parent
sys.path.insert(0,str(RUNTIME))
from server import serve
if __name__ == "__main__": serve(ROOT)
