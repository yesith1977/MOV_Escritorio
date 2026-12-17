import requests
import config

from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QPushButton
)

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon

class DetalleActivoWindow(QWidget):

    def __init__(self, id_activo):

        super().__init__()

        self.setWindowIcon(
            QIcon("assets/logo.ico")
        )

        self.id_activo = id_activo

        self.setWindowTitle("Detalle del Activo")
        self.resize(1000, 700)
        self.setMinimumSize(1000, 700)
        self.layout = QVBoxLayout()

        # ===== TITULO =====

        titulo = QLabel("📦 Detalle del Activo")

        titulo.setStyleSheet("""
            background-color:#08142F;
            color:white;
            font-size:18px;
            font-weight:bold;
            padding:12px;
            border-radius:6px;
        """)

        self.layout.addWidget(titulo)

        btnRegresar = QPushButton("← Regresar")

        btnRegresar.setFixedSize(100, 32)

        btnRegresar.setStyleSheet("""
        QPushButton{
            background-color:#DC3545;
            color:white;
            font-size:12px;
            font-weight:bold;
            border:none;
            border-radius:5px;
            padding:4px;
        }

        QPushButton:hover{
            background-color:#BB2D3B;
        }

        QPushButton:pressed{
            background-color:#A52834;
        }
        """)

        btnRegresar.clicked.connect(self.close)

        self.layout.addWidget(btnRegresar)

        # ===== LABELS =====

        self.lblRPM = QLabel()
        self.lblMarca = QLabel()
        self.lblSerial = QLabel()
        self.lblResponsable = QLabel()
        self.lblEstado = QLabel()
        self.lblMovimiento = QLabel()
        self.lblFecha = QLabel()

        for lbl in [
            self.lblRPM,
            self.lblMarca,
            self.lblSerial,
            self.lblResponsable,
            self.lblEstado,
            self.lblMovimiento,
            self.lblFecha
        ]:
            lbl.setStyleSheet("""
                font-size:14px;
                font-weight:bold;
                padding:4px;
                color:#2c3e50;
            """)

        # ===== PANEL INFORMACION =====

        infoWidget = QWidget()

        infoWidget.setStyleSheet("""
            background:white;
            border:1px solid #dcdcdc;
            border-radius:6px;
            padding:10px;
        """)

        infoLayout = QVBoxLayout()

        infoLayout.addWidget(self.lblRPM)
        infoLayout.addWidget(self.lblMarca)
        infoLayout.addWidget(self.lblSerial)
        infoLayout.addWidget(self.lblResponsable)
        infoLayout.addWidget(self.lblEstado)
        infoLayout.addWidget(self.lblMovimiento)
        infoLayout.addWidget(self.lblFecha)

        infoWidget.setLayout(infoLayout)

        self.layout.addWidget(infoWidget)

        # ===== TITULO HISTORIAL =====

        lblHistorial = QLabel("📋 Historial de Movimientos")

        lblHistorial.setStyleSheet("""
            font-size:16px;
            font-weight:bold;
            color:#08142F;
            padding-top:10px;
            padding-bottom:5px;
        """)

        self.layout.addWidget(lblHistorial)

        # ===== TABLA HISTORIAL =====

        self.tablaHistorial = QTableWidget()

        self.tablaHistorial.setColumnCount(4)

        self.tablaHistorial.setHorizontalHeaderLabels([
            "Fecha",
            "Movimiento",
            "Ciudad",
            "Oficina"
        ])

        self.tablaHistorial.setStyleSheet("""
            QTableWidget {
                font-size:14px;
                gridline-color:#dcdcdc;
            }

            QHeaderView::section {
                background-color:#08142F;
                color:white;
                font-size:13px;
                font-weight:bold;
                padding:6px;
            }
        """)

        self.tablaHistorial.verticalHeader().setDefaultSectionSize(32)

        for i in range(4):
            self.tablaHistorial.horizontalHeader().setSectionResizeMode(
                i,
                QHeaderView.ResizeMode.Stretch
            )

        self.layout.addWidget(self.tablaHistorial)

        self.setLayout(self.layout)

        self.cargar_datos()
        self.cargar_historial()

    def cargar_datos(self):

        if not config.TOKEN:

            self.lblRPM.setText(
                "Error: sesión no válida"
            )

            return

        url = (
            f"https://activos.susoftware.net/api/activo/"
            f"{self.id_activo}"
        )

        headers = {
            "Authorization": f"Bearer {config.TOKEN}",
            "Accept": "application/json"
        }

        respuesta = requests.get(
            url,
            headers=headers,
            timeout=10
        )

        respuesta.raise_for_status()

        activo = respuesta.json()
        #int(activo)

        self.lblRPM.setText(
            f"RPM: {activo.get('rpm', '')}"
        )

        self.lblMarca.setText(
            f"Marca: {activo.get('marca', '')}"
        )

        self.lblSerial.setText(
            f"Serial: {activo.get('serial_sn', '')}"
        )

        self.lblResponsable.setText(
            f"Responsable: {activo.get('responsable_nombre', '')}"
        )

        estado = str(activo.get("estado", ""))

        if estado == "1":

            self.lblEstado.setText("🟢 ACTIVO")

            self.lblEstado.setStyleSheet("""
                background:#d4edda;
                color:#155724;
                font-size:14px;
                font-weight:bold;
                padding:8px;
                border-radius:5px;
            """)

        else:

            self.lblEstado.setText("🔴 INACTIVO")

            self.lblEstado.setStyleSheet("""
                background:#f8d7da;
                color:#721c24;
                font-size:14px;
                font-weight:bold;
                padding:8px;
                border-radius:5px;
            """)

        self.lblMovimiento.setText(
            f"Último movimiento: {activo.get('ultimo_movimiento_nombre', '')}"
        )

        self.lblFecha.setText(
            f"Fecha: {activo.get('fecha_ultimo_mov', '')}"
        )

    def cargar_historial(self):

        headers = {
            "Authorization": f"Bearer {config.TOKEN}",
            "Accept": "application/json"
        }

        url = (
            f"https://activos.susoftware.net/api/activo/"
            f"{self.id_activo}/historial"
        )

        respuesta = requests.get(
            url,
            headers=headers,
            timeout=10
        )

        respuesta.raise_for_status()

        historial = respuesta.json()

        self.tablaHistorial.setRowCount(
            len(historial)
        )

        for fila, registro in enumerate(historial):

            item = QTableWidgetItem(
                str(registro.get("fecha_movimiento", ""))
            )
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.tablaHistorial.setItem(fila, 0, item)

            item = QTableWidgetItem(
                str(registro.get("movimiento_nombre", ""))
            )
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.tablaHistorial.setItem(fila, 1, item)

            item = QTableWidgetItem(
                str(registro.get("ciudad_nombre", ""))
            )
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.tablaHistorial.setItem(fila, 2, item)

            item = QTableWidgetItem(
                str(registro.get("oficina_nombre", ""))
            )
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.tablaHistorial.setItem(fila, 3, item)