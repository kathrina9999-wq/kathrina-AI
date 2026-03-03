import sys
import os
import asyncio
import threading

# السطر السحري لمنع تهنيج كارت الشاشة في أوبونتو
os.environ["QT_VIDEO_GL_DEFAULT"] = "1"

from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtMultimediaWidgets import QVideoWidget
from PySide6.QtCore import Qt, QUrl, QPoint, QTimer

class KathrinaAllInOne(QWidget):
    def __init__(self):
        super().__init__()
        # إعدادات الشاشة الشفافة والظهور فوق الكل
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground, True)
        
        self.player = QMediaPlayer()
        self.video_widget = QVideoWidget()
        self.audio_output = QAudioOutput()
        self.player.setVideoOutput(self.video_widget)
        self.player.setAudioOutput(self.audio_output)
        self.audio_output.setVolume(0)

        layout = QVBoxLayout(self)
        layout.addWidget(self.video_widget)
        layout.setContentsMargins(0, 0, 0, 0)

        self.current_video = ""
        self.play_video("1.webm")
        
        # تايمر داخلي لمراقبة الأوامر اللي بتوصل من الإنترنت
        self.timer = QTimer()
        self.timer.timeout.connect(self.check_external_signals)
        self.timer.start(500)

        self.resize(500, 500)
        self.show()

    def play_video(self, filename):
        if self.current_video == filename:
            return
        path = os.path.abspath(filename)
        if os.path.exists(path):
            self.player.stop() # إغلاق الفيديو القديم تماماً لتجنب الانهيار
            self.player.setSource(QUrl.fromLocalFile(path))
            self.player.setLoops(QMediaPlayer.Infinite)
            self.player.play()
            self.current_video = filename
            print(f"تم الانتقال بنجاح إلى: {filename}")

    def check_external_signals(self):
        # مراقبة ملف الإشارات cmd.txt
        if os.path.exists("cmd.txt"):
            try:
                with open("cmd.txt", "r") as f:
                    cmd = f.read().strip()
                if cmd in "12345":
                    self.play_video(f"{cmd}.webm")
                os.remove("cmd.txt")
            except: pass

    # تحكم يدوي بالكيبورد (1-5)
    def keyPressEvent(self, event):
        if event.text() in "12345":
            self.play_video(f"{event.text()}.webm")

    # تحريك كاثرينا بالماوس
    def mousePressEvent(self, event): self.oldPos = event.globalPosition().toPoint()
    def mouseMoveEvent(self, event):
        delta = QPoint(event.globalPosition().toPoint() - self.oldPos)
        self.move(self.x() + delta.x(), self.y() + delta.y())
        self.oldPos = event.globalPosition().toPoint()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = KathrinaAllInOne()
    sys.exit(app.exec())
