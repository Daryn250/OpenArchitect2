from PySide6.QtWidgets import (
    QGraphicsView,
    QGraphicsScene,
)

from PySide6.QtCore import (
    Qt, QPointF, QRectF
)

from PySide6.QtGui import QPen, QBrush, QColor

from tools.wall import WallItem

class CanvasView(QGraphicsView):
    def __init__(self):
        super().__init__()
        
        self.setBackgroundBrush(QBrush(QColor("#FFFFFF")))

        # Create scene

        self.scene = QGraphicsScene(self)
        self.setScene(self.scene)

        self.drawing = False
        self.start_pos = None
        self.preview_wall = None

        self.grid_visible = True
        self.grid_size = 20
        self.snapping = True

        # Enable anti-aliasing (important for CAD feel)
        self.setRenderHint(self.renderHints() | self.renderHints().Antialiasing)

        # Improve interaction feel
        self.setMouseTracking(True)
        self.setTransformationAnchor(QGraphicsView.AnchorUnderMouse)
        self.setResizeAnchor(QGraphicsView.AnchorUnderMouse)

    def drawBackground(self, painter, rect: QRectF):
        if not self.grid_visible:
            return

        super().drawBackground(painter, rect)

        minor = self.grid_size
        major = self.grid_size * 5

        left = int(rect.left()) - (int(rect.left()) % minor)
        top = int(rect.top()) - (int(rect.top()) % minor)

        for x in range(left, int(rect.right()), minor):
            if x % major == 0:
                pen = QPen(QColor(160, 160, 160))
            else:
                pen = QPen(QColor(220, 220, 220))

            pen.setWidth(0)
            painter.setPen(pen)
            painter.drawLine(x, rect.top(), x, rect.bottom())

        for y in range(top, int(rect.bottom()), minor):
            if y % major == 0:
                pen = QPen(QColor(160, 160, 160))
            else:
                pen = QPen(QColor(220, 220, 220))

            pen.setWidth(0)
            painter.setPen(pen)
            painter.drawLine(rect.left(), y, rect.right(), y)

    def snap(self, pos): # Snap to grid pos
        grid = self.grid_size
        x = round(pos.x() / grid) * grid
        y = round(pos.y() / grid) * grid
        return QPointF(x, y)

    # Mouse press → start drawing
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drawing = True
            self.start_pos = self.mapToScene(event.position().toPoint())
            if self.snapping:
                self.start_pos = self.snap(self.start_pos)

            # Create preview wall
            self.preview_wall = WallItem(self.start_pos, self.start_pos, thickness=20)
            self.scene.addItem(self.preview_wall)

        super().mousePressEvent(event)

    # Mouse move → update line preview
    def mouseMoveEvent(self, event):
        if self.drawing and self.preview_wall:
            current_pos = self.mapToScene(event.position().toPoint())
            
            if self.snapping:
                current_pos = self.snap(current_pos)

            self.preview_wall.setEndPoint(current_pos)

        super().mouseMoveEvent(event)

    # Mouse release → finalize line
    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton and self.drawing:
            self.drawing = False

            # Final wall already exists (preview becomes permanent)
            self.preview_wall = None

        super().mouseReleaseEvent(event)

    # Mouse wheel → zoom
    def wheelEvent(self, event):
        zoom_factor = 1.01

        if event.angleDelta().y() > 0:
            self.scale(zoom_factor, zoom_factor)
        else:
            self.scale(1 / zoom_factor, 1 / zoom_factor)