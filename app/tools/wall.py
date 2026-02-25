from PySide6.QtWidgets import QGraphicsItem
from PySide6.QtGui import QPen, QBrush, QColor, QPainterPath, QPainter, Qt
from PySide6.QtCore import QRectF, QPointF
import math

class WallItem(QGraphicsItem):
    def __init__(self, start, end, thickness=20):
        super().__init__()
        self.start = start
        self.end = end
        self.thickness = thickness

        

    def setEndPoint(self, point):
        self.prepareGeometryChange()
        self.end = point
    
    def allowMovable(self):
        self.setFlags(
            QGraphicsItem.ItemIsSelectable |
            QGraphicsItem.ItemIsMovable
        )

    def boundingRect(self):
        extra = self.thickness
        rect = QRectF(self.start, self.end).normalized()
        return rect.adjusted(-extra, -extra, extra, extra)

    def paint(self, painter, option, widget=None):
        painter.setRenderHint(QPainter.Antialiasing)

        dx = self.end.x() - self.start.x()
        dy = self.end.y() - self.start.y()
        length = math.hypot(dx, dy)

        if length == 0:
            return

        nx = -dy / length
        ny = dx / length
        half = self.thickness / 2

        p1 = QPointF(self.start.x() + nx * half, self.start.y() + ny * half)
        p2 = QPointF(self.end.x() + nx * half, self.end.y() + ny * half)
        p3 = QPointF(self.end.x() - nx * half, self.end.y() - ny * half)
        p4 = QPointF(self.start.x() - nx * half, self.start.y() - ny * half)

        path = QPainterPath()
        path.moveTo(p1)
        path.lineTo(p2)
        path.lineTo(p3)
        path.lineTo(p4)
        path.closeSubpath()

        painter.setPen(Qt.NoPen)
        painter.setBrush(QColor(0, 0, 0))
        painter.drawPath(path)