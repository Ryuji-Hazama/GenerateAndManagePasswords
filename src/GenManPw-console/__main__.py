import maplex
import pathlib
import sys

sys.path.append(str(pathlib.Path(__file__).resolve().parent.parent))

from src.GenManPw.GenManPw import GenManPw

class GMPConsole:

    def __init__(self):

        self.logger = maplex.getLogger(__name__)
        self.gmp = GenManPw()

        config = maplex.MapleJson("config.json")

    def run(self):

        try:

            self.logger.info("START")

if __name__ == "__main__":
    console = GMPConsole()
    console.run()