"""Install the project's third-party dependencies.
**** RUN THIS FIRST ****
"""

import subprocess
import sys


if __name__ == "__main__":
    raise SystemExit(
        subprocess.call(
            [
                sys.executable,
                "-m",
                "pip",
                "install",
                "remotezip",
                "Pillow",
                "pandas",
                "numpy",
                "matplotlib",
                "scikit-learn",
                "opencv-python",
                "tensorflow",
            ]
        )
    )
