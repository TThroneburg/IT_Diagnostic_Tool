## IMPORTS ##

from diagnostics.system import run_system_diagnostics
from pprint import pprint


def main() -> None:
    pprint(run_system_diagnostics())
    
if __name__=="__main__":
    main()