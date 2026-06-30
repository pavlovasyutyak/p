import sys
import os
from PyQt5 import QtWidgets

# Add the current directory to sys.path so we can import our modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ui.main_window import MainWindow
from core.browser import AssetBrowserCore

def main():
    app = QtWidgets.QApplication(sys.argv)

    # Path to the assets folder
    # Assuming this script is in asset_manager/main.py
    # and assets is in asset_manager/assets/
    base_dir = os.path.dirname(os.path.abspath(__file__))
    assets_path = os.path.join(base_dir, "assets")

    # Create assets folder if it doesn't exist (for robustness)
    if not os.path.exists(assets_path):
        os.makedirs(assets_path)

    window = MainWindow()

    # Initialize the core logic
    browser_core = AssetBrowserCore(window, assets_path)

    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
