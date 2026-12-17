import requests
import config

from PyQt6.QtWidgets import (
    QWidget,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QLineEdit,
    QMessageBox,
    QLabel,
    QHeaderView
)

from detalle_activo import DetalleActivoWindow
from PyQt6.QtWidgets import QWidget
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon

class ActivosView(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowIcon(
            QIcon("assets/logo.ico")
        )


        layout = QVBoxLayout()

        # =====================================
        # TITULO
        # =====================================

        titulo = QLabel("📦 Activos")

        titulo.setStyleSheet("""
        font-size:26px;
        font-weight:bold;
        color:white;
        background:#08142F;
        padding:15px;
        border-radius:8px;
        """)

        layout.addWidget(titulo)

        # =====================================
        # BUSQUEDA
        # =====================================

        self.txtBuscar = QLineEdit()

        self.txtBuscar.setPlaceholderText(
            "Buscar por RPM, Serial, Responsable o Marca"
        )

        self.txtBuscar.setStyleSheet("""
        padding:10px;
        border:1px solid #CCCCCC;
        border-radius:5px;
        font-size:14px;
        """)

        layout.addWidget(self.txtBuscar)

        # =====================================
        # BOTONES
        # =====================================

        self.btnBuscar = QPushButton("Buscar")

        self.btnLimpiar = QPushButton("Limpiar")

        #self.btnNuevo = QPushButton(
           # "➕ Nuevo Activo"
        #)

        self.btnBuscar.clicked.connect(
            self.buscar_activo
        )

        self.btnLimpiar.clicked.connect(
            self.limpiar_busqueda
        )

        self.btnBuscar.setFixedSize(100, 35)

        self.btnLimpiar.setFixedSize(100, 35)

        #self.btnNuevo.setFixedSize(150, 35)

        self.btnBuscar.setStyleSheet("""
        background:#0D6EFD;
        color:white;
        font-weight:bold;
        border-radius:6px;
        """)

        self.btnLimpiar.setStyleSheet("""
        background:#6C757D;
        color:white;
        font-weight:bold;
        border-radius:6px;
        """)

        #self.btnNuevo.setStyleSheet("""
       # background:#198754;
        #color:white;
        #font-weight:bold;
        #3border-radius:6px;
        #""")

        filaBotones = QHBoxLayout()

        filaBotones.addWidget(
            self.btnBuscar
        )

        filaBotones.addWidget(
            self.btnLimpiar
        )

        filaBotones.addStretch()

        #filaBotones.addWidget(
            #self.btnNuevo
        #)

        layout.addLayout(
            filaBotones
        )

        # =====================================
        # TABLA
        # =====================================

        self.tabla = QTableWidget()

        self.tabla.setMinimumHeight(500)

        self.tabla.setColumnCount(7)

        self.tabla.setHorizontalHeaderLabels([
            "ID",
            "RPM",
            "TIPO",
            "MARCA",
            "SERIAL",
            "RESPONSABLE",
            "ACCIONES"
        ])

        self.tabla.setStyleSheet("""
        QTableWidget {
            font-size: 15px;
        }

        QHeaderView::section {
            font-size: 15px;
            font-weight: bold;
            padding: 6px;
        }
        """)

        self.tabla.verticalHeader().setDefaultSectionSize(38)

        header = self.tabla.horizontalHeader()

        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(6, QHeaderView.ResizeMode.ResizeToContents)

        self.tabla.setColumnWidth(5, 90)

        self.tabla.verticalHeader().setVisible(
            False
        )

        self.tabla.setAlternatingRowColors(
            True
        )

        self.tabla.cellDoubleClicked.connect(
            self.ver_detalle
        )

        layout.addWidget(
            self.tabla
        )

        self.setLayout(layout)

        self.cargar_activos()

    # =====================================
    # CARGAR ACTIVOS
    # =====================================

    def cargar_activos(self):

        try:

            headers = {
                "Authorization": f"Bearer {config.TOKEN}",
                "Accept": "application/json"
            }

            respuesta = requests.get(
                "https://activos.susoftware.net/api/activos-desktop",
                headers=headers,
                timeout=10
            )

            respuesta.raise_for_status()

            datos = respuesta.json()
            #print(datos[0])
            self.tabla.setRowCount(
                len(datos)
            )

            for fila, activo in enumerate(datos):

                item = QTableWidgetItem(str(activo.get("idact", "")))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.tabla.setItem(fila, 0, item)

                item = QTableWidgetItem(str(activo.get("rpm", "")))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.tabla.setItem(fila, 1, item)

                item = QTableWidgetItem(str(activo.get("tipo_nombre", "")))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.tabla.setItem(fila, 2, item)

                item = QTableWidgetItem(str(activo.get("marca", "")))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.tabla.setItem(fila, 3, item)

                item = QTableWidgetItem(str(activo.get("serial_sn", "")))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.tabla.setItem(fila, 4, item)

                item = QTableWidgetItem(str(activo.get("responsable_nombre", "")))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.tabla.setItem(fila, 5, item)

                contenedor = QWidget()

                layoutAcciones = QHBoxLayout()

                layoutAcciones.setContentsMargins(0, 0, 0, 0)
                layoutAcciones.setSpacing(4)
                layoutAcciones.setAlignment(Qt.AlignmentFlag.AlignCenter)

                btnVer = QPushButton("👁")

                id_activo = activo.get("idact")

                btnVer.clicked.connect(
                    lambda checked, id=id_activo:
                    self.ver_detalle_activo(id)
                )

                #btnEditar = QPushButton("✏")

                btnVer.setStyleSheet("""
                background-color:#0D6EFD;
                color:white;
                font-size:12px;
                font-weight:bold;
                border-radius:4px;
                padding:2px;
                """)

                #btnEditar.setStyleSheet("""
                #background-color:#FFC107;
                #color:black;
                #font-size:12px;
                #font-weight:bold;
                #border-radius:4px;
                #padding:2px;
                #""")

                btnVer.setFixedSize(28, 22)
                #btnEditar.setFixedSize(28, 22)

                layoutAcciones.addWidget(btnVer)
                #layoutAcciones.addWidget(btnEditar)

                contenedor.setLayout(layoutAcciones)

                header = self.tabla.horizontalHeader()

                self.tabla.setCellWidget(
                    fila,
                    6,
                    contenedor
                    )


        except Exception as e:
            #print("ERROR:", str(e))
            QMessageBox.critical(
                self,
                "Error",
                str(e)
            )

    # =====================================
    # BUSCAR
    # =====================================

    def buscar_activo(self):

        texto = self.txtBuscar.text().strip()

        if texto == "":
            self.cargar_activos()
            return

        try:

            headers = {
                "Authorization": f"Bearer {config.TOKEN}",
                "Accept": "application/json"
            }

            respuesta = requests.get(
                f"https://activos.susoftware.net/api/buscar-activos/{texto}",
                headers=headers,
                timeout=10
            )

            respuesta.raise_for_status()

            datos = respuesta.json()

            self.tabla.setRowCount(
                len(datos)
            )

            for fila, activo in enumerate(datos):

                self.tabla.setItem(
                    fila,
                    0,
                    QTableWidgetItem(
                        str(activo.get("idact", ""))
                    )
                )

                self.tabla.setItem(
                    fila,
                    1,
                    QTableWidgetItem(
                        str(activo.get("rpm", ""))
                    )
                )

                self.tabla.setItem(
                    fila,
                    2,
                    QTableWidgetItem(
                        str(activo.get("marca", ""))
                    )
                )

        except Exception as e:

            QMessageBox.critical(
                self,
                "Error",
                str(e)
            )

    def limpiar_formulario(self):

        self.txtBuscar.clear()

        self.tabla.clearSelection()

        self.cargar_activos()

        self.tabla.scrollToTop()

        self.tabla.setCurrentCell(-1, -1)

        self.txtBuscar.setFocus()

    # =====================================
    # LIMPIAR
    # =====================================

    def limpiar_busqueda(self):

        self.txtBuscar.clear()

        self.cargar_activos()

    def ver_detalle_activo(self, id_activo):

        self.detalle = DetalleActivoWindow(id_activo)

        self.detalle.show()

    # =====================================
    # DETALLE
    # =====================================

    def ver_detalle(self, fila, columna):

        item = self.tabla.item(
            fila,
            0
        )

        if not item:
            return

        id_activo = int(
            item.text()
        )

        self.detalle = DetalleActivoWindow(
            id_activo
        )

        self.detalle.show()