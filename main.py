import sys
from pathlib import Path

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QPushButton,
    QLabel,
    QLineEdit,
    QFileDialog,
    QVBoxLayout,
    QHBoxLayout,
)

from encoder import (
    get_duration,
    calculate_video_bitrate,
    compress,
)


class Compressor(QWidget):
    def __init__(self):
        super().__init__()

        self.video_file = None

        self.setWindowTitle("Video Compressor")
        self.resize(450, 200)

        self.file_label = QLabel("No video selected")

        self.size_input = QLineEdit()
        self.size_input.setText("100")
        self.size_input.setPlaceholderText("Target size MB")

        self.select_button = QPushButton("Select Video")
        self.compress_button = QPushButton("Compress")

        self.status = QLabel("Ready")

        layout = QVBoxLayout()

        row = QHBoxLayout()
        row.addWidget(self.size_input)
        row.addWidget(QLabel("MB"))

        layout.addWidget(self.file_label)
        layout.addLayout(row)
        layout.addWidget(self.select_button)
        layout.addWidget(self.compress_button)
        layout.addWidget(self.status)

        self.setLayout(layout)

        self.select_button.clicked.connect(self.select_video)
        self.compress_button.clicked.connect(self.compress_video)


    def select_video(self):
        file, _ = QFileDialog.getOpenFileName(
            self,
            "Select Video",
            "",
            "Video Files (*.mp4 *.mkv *.webm *.mov)"
        )

        if file:
            self.video_file = file
            self.file_label.setText(file)
            self.status.setText("Video selected")


    def compress_video(self):
        if not self.video_file:
            self.status.setText("Select a video first")
            return

        try:
            target_mb = float(self.size_input.text())

            self.status.setText("Analyzing video...")

            duration = get_duration(
                self.video_file
            )

            bitrate = calculate_video_bitrate(
                target_mb,
                duration
            )

            output = str(
                Path(self.video_file)
                .with_name(
                    Path(self.video_file).stem
                    + ".compressed.mp4"
                )
            )

            self.status.setText(
                f"Encoding at {bitrate} kbps..."
            )

            compress(
                self.video_file,
                output,
                bitrate
            )

            self.status.setText(
                f"Done:\n{output}"
            )

        except Exception as e:
            self.status.setText(
                f"Error: {e}"
            )


app = QApplication(sys.argv)

window = Compressor()
window.show()

sys.exit(app.exec())