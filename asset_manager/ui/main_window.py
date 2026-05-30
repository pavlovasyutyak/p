from PyQt5 import QtWidgets, QtCore, QtGui

class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("3D Asset Manager")
        self.resize(1200, 700)

        self.setup_ui()

    def setup_ui(self):
        central_widget = QtWidgets.QWidget()
        self.setCentralWidget(central_widget)
        layout = QtWidgets.QVBoxLayout(central_widget)

        # Splitter to allow resizing of panels
        self.splitter = QtWidgets.QSplitter(QtCore.Qt.Horizontal)

        # Left Panel: Folder Tree
        self.folder_tree = QtWidgets.QTreeView()
        self.folder_tree.setHeaderHidden(True)
        # Hide all columns except the first one (name)
        self.folder_tree.setColumnHidden(1, True)
        self.folder_tree.setColumnHidden(2, True)
        self.folder_tree.setColumnHidden(3, True)
        self.splitter.addWidget(self.folder_tree)

        # Middle Panel: File List
        self.file_list = QtWidgets.QListView()
        self.file_list.setViewMode(QtWidgets.QListView.IconMode)
        self.file_list.setIconSize(QtCore.QSize(128, 128))
        self.file_list.setGridSize(QtCore.QSize(150, 150))
        self.file_list.setResizeMode(QtWidgets.QListView.Adjust)
        self.file_list.setWordWrap(True)
        self.splitter.addWidget(self.file_list)

        # Right Panel: Preview Area
        self.preview_container = QtWidgets.QFrame()
        self.preview_container.setFrameShape(QtWidgets.QFrame.StyledPanel)
        preview_layout = QtWidgets.QVBoxLayout(self.preview_container)

        self.preview_label = QtWidgets.QLabel("No Selection")
        self.preview_label.setAlignment(QtCore.Qt.AlignCenter)
        self.preview_label.setMinimumWidth(250)
        preview_layout.addWidget(self.preview_label)

        self.file_info_label = QtWidgets.QLabel("")
        self.file_info_label.setAlignment(QtCore.Qt.AlignCenter)
        preview_layout.addWidget(self.file_info_label)

        self.splitter.addWidget(self.preview_container)

        # Set initial sizes for the splitter
        self.splitter.setStretchFactor(0, 1)
        self.splitter.setStretchFactor(1, 2)
        self.splitter.setStretchFactor(2, 1)

        layout.addWidget(self.splitter)

        # Status bar
        self.statusBar().showMessage("Ready")
