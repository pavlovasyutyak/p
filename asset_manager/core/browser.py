import os
from PyQt5 import QtWidgets, QtCore, QtGui

class AssetBrowserCore:
    def __init__(self, main_window, root_path):
        self.window = main_window
        self.root_path = os.path.abspath(root_path)

        # Setup Models
        self.setup_models()

        # Connect Signals
        self.connect_signals()

    def setup_models(self):
        # Folder Model for the Tree View
        self.folder_model = QtWidgets.QFileSystemModel()
        self.folder_model.setRootPath(self.root_path)
        self.folder_model.setFilter(QtCore.QDir.NoDotAndDotDot | QtCore.QDir.AllDirs)

        self.window.folder_tree.setModel(self.folder_model)
        self.window.folder_tree.setRootIndex(self.folder_model.index(self.root_path))

        # File Model for the List View
        self.file_model = QtWidgets.QFileSystemModel()
        self.file_model.setRootPath(self.root_path)
        self.file_model.setFilter(QtCore.QDir.NoDotAndDotDot | QtCore.QDir.Files)
        # Filter for images to show previews
        self.file_model.setNameFilters(["*.png", "*.jpg", "*.jpeg", "*.bmp"])
        self.file_model.setNameFilterDisables(False)

        self.window.file_list.setModel(self.file_model)

    def connect_signals(self):
        # When a folder is clicked in the tree view
        self.window.folder_tree.clicked.connect(self.on_folder_clicked)

        # When a file is clicked in the list view
        self.window.file_list.clicked.connect(self.on_file_clicked)

    def on_folder_clicked(self, index):
        path = self.folder_model.filePath(index)
        self.window.file_list.setRootIndex(self.file_model.index(path))
        self.window.statusBar().showMessage(f"Selected Folder: {path}")

    def on_file_clicked(self, index):
        path = self.file_model.filePath(index)
        self.update_preview(path)
        self.window.statusBar().showMessage(f"Selected File: {path}")

    def update_preview(self, path):
        pixmap = QtGui.QPixmap(path)
        if not pixmap.isNull():
            # Scale the image to fit the label, maintaining aspect ratio
            scaled_pixmap = pixmap.scaled(
                self.window.preview_label.size(),
                QtCore.Qt.KeepAspectRatio,
                QtCore.Qt.SmoothTransformation
            )
            self.window.preview_label.setPixmap(scaled_pixmap)

            # Show file info
            file_name = os.path.basename(path)
            file_size = os.path.getsize(path) / 1024 # KB
            self.window.file_info_label.setText(f"{file_name}\n({file_size:.2f} KB)")
        else:
            self.window.preview_label.setText("Preview not available")
            self.window.file_info_label.setText("")
