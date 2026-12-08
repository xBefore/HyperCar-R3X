"""Display generated supplier references in a running OCP Viewer."""
from pathlib import Path
import argparse
from build123d import import_step, Pos
from ocp_viewer import show

parser = argparse.ArgumentParser()
parser.add_argument('--port', type=int, default=3953)
args = parser.parse_args()
p = Path(__file__).resolve().parents[1] / 'assets' / 'standardized'
driver = import_step(p / 'motor_driver_d153c.step')
gray = import_step(p / 'grayscale_yb_mvx05.step')
show(driver, Pos(70, 0, 0) * gray, names=['D153C - reference', 'YB-MVX05 - reference'], port=args.port, reset_camera='reset')
