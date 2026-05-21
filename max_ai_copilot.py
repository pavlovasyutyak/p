import sys
from PySide2 import QtWidgets, QtCore

# Placeholder for Gemini API integration
def call_gemini_api(prompt):
    """
    Placeholder function for Google Gemini API web request.
    To be integrated later.
    """
    pass

class MaxAICopilot(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super(MaxAICopilot, self).__init__(parent)

        self.setWindowTitle("Max AI Copilot")
        self.resize(400, 500)

        # Set window to be a floating tool window
        self.setWindowFlags(QtCore.Qt.Window)

        self.init_ui()

    def init_ui(self):
        layout = QtWidgets.QVBoxLayout(self)

        # 1. Read-only text area for chat history
        self.chat_history = QtWidgets.QTextEdit()
        self.chat_history.setReadOnly(True)
        layout.addWidget(self.chat_history)

        # 2. Text input field for user prompt
        self.input_field = QtWidgets.QLineEdit()
        self.input_field.setPlaceholderText("Type your prompt here...")
        self.input_field.returnPressed.connect(self.send_message)
        layout.addWidget(self.input_field)

        # 3. Send button
        self.send_button = QtWidgets.QPushButton("Send")
        self.send_button.clicked.connect(self.send_message)
        layout.addWidget(self.send_button)

    def send_message(self):
        text = self.input_field.text().strip()
        if text:
            # Print "User: [text]" into chat history
            self.chat_history.append(f"User: {text}")

            # Clear the input field
            self.input_field.clear()

            # Call placeholder function
            call_gemini_api(text)

def main():
    # Attempt to get 3ds Max main window as parent
    parent = None
    try:
        from pymxs import runtime
        max_hwnd = runtime.windows.getMAXHWND()
        parent = QtWidgets.QWidget.find(max_hwnd)
    except (ImportError, AttributeError):
        # Fallback for non-3ds Max environments (e.g. testing)
        pass

    # Check if an instance already exists to avoid multiple windows
    # (Optional but good practice in DCCs)

    global max_ai_window
    try:
        max_ai_window.close()
        max_ai_window.deleteLater()
    except:
        pass

    max_ai_window = MaxAICopilot(parent)
    max_ai_window.show()

if __name__ == "__main__":
    # If running inside 3ds Max, we might already have a QApplication
    app = QtWidgets.QApplication.instance()
    if not app:
        app = QtWidgets.QApplication(sys.argv)
        main()
        sys.exit(app.exec_())
    else:
        main()
