import requests
import config
 
from PyQt6.QtCore import Qt, QDate
from PyQt6.QtGui import QColor
 
from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QGridLayout,
    QHBoxLayout,
    QComboBox,
    QTextEdit,
    QPushButton,
    QDateEdit,
    QLineEdit,
    QMessageBox
)
 
 
class MovimientosView(QWidget):
 
    def __init__(self):
        super().__init__()
 
        self.crear_interfaz()
 
        self.cargar_activos()
        self.cargar_movimientos()
        self.cargar_ciudades()
 
    def crear_interfaz(self):

        layout = QVBoxLayout()

        # =========================
        # TITULO
        # =========================

        titulo = QLabel("🔄  Registrar Movimiento")

        titulo.setFixedHeight(65)

        titulo.setStyleSheet("""
        font-size:26px;
        font-weight:bold;
        color:white;
        background:#08142F;
        padding:15px;
        border-radius:8px;
        """)

        layout.addWidget(titulo)
        layout.addSpacing(50)
        # =========================
        # CONTROLES
        # =========================

        self.cmbActivo = QComboBox()
        self.cmbMovimiento = QComboBox()
        self.cmbMovimiento.currentIndexChanged.connect(
        self.validar_movimiento
        )
        self.cmbMovimiento.currentIndexChanged.connect(
            self.cambiar_visibilidad_campos
        )
        self.cmbCiudad = QComboBox()
        self.cmbOficina = QComboBox()
        self.fecha = QDateEdit()
        self.fecha.setCalendarPopup(True)
        self.fecha.setDate(QDate.currentDate())
        self.fecha.setDisplayFormat("dd/MM/yyyy")
        self.fecha.setMaximumWidth(180)

        self.txtNombreRecibe = QLineEdit()
        self.txtGuia = QLineEdit()

        self.txtObservacion = QTextEdit()
        self.txtObservacion.setFixedHeight(60)

        estilo_campos = """
            font-size:16px;
            padding:6px;
        """

        for control in [
            self.cmbActivo,
            self.cmbMovimiento,
            self.cmbCiudad,
            self.cmbOficina,
            self.fecha,
            self.txtNombreRecibe,
            self.txtGuia
        ]:

            control.setStyleSheet(estilo_campos)
            control.setMinimumHeight(2)

        self.txtObservacion.setStyleSheet(estilo_campos)

        # =========================
        # GRID
        # =========================

        grid = QGridLayout()

        grid.setVerticalSpacing(15)

        estilo_label = """
            font-size:16px;
            font-weight:bold;
            color:#111827;
        """

        lblActivo = QLabel("Activo (RPM)")
        lblMovimiento = QLabel("Tipo Movimiento")
        lblFecha = QLabel("Fecha")

        lblActivo.setStyleSheet(estilo_label)
        lblMovimiento.setStyleSheet(estilo_label)
        lblFecha.setStyleSheet(estilo_label)

        grid.addWidget(lblActivo, 0, 0)
        grid.addWidget(lblMovimiento, 0, 1)
        grid.addWidget(lblFecha, 0, 2)

        grid.addWidget(self.cmbActivo, 1, 0)
        grid.addWidget(self.cmbMovimiento, 1, 1)
        grid.addWidget(self.fecha, 1, 2)

        self.cardUltimoMov = QLabel("🔄 ÚLTIMO MOVIMIENTO\n\n-")
        self.cardActivo = QLabel("📦 ACTIVO\n\n-")
        self.cardMarca = QLabel("🏷 MARCA\n\n-")
        self.cardSerial = QLabel("🖥 SERIAL\n\n-")
        self.cardModelo = QLabel("📦 MODELO\n\n-")
        self.btnNuevo = QPushButton("🔄 Nuevo"
)

        for card in [
            self.cardUltimoMov,
            self.cardActivo,
            self.cardMarca,
            self.cardSerial,
            self.cardModelo
        ]:
            card.setFixedHeight(75)

            card.setStyleSheet("""
        QLabel{
            background:#DCE8F8;
            border:1px solid #9BBDF0;
            border-radius:6px;
            padding:8px;
            color:#1F2937;
            font-size:11px;
        }
            """)

            card.hide()

        grid.addWidget(self.cardActivo, 2, 0)
        grid.addWidget(self.cardMarca, 2, 1)
        grid.addWidget(self.cardSerial, 2, 2)
        grid.addWidget(self.cardModelo, 2, 3)
        grid.addWidget(self.cardUltimoMov, 2, 4)

        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 1)
        grid.setColumnStretch(2, 1)
        grid.setColumnStretch(3, 1)
        grid.setColumnStretch(4, 1)

        grid.setRowMinimumHeight(2, 5)

        self.lblCiudad = QLabel("Ciudad")
        self.lblOficina = QLabel("Oficina")
        self.lblNombre = QLabel("Nombre")
        self.lblGuia = QLabel("Guía")

        self.lblCiudad.setStyleSheet(estilo_label)
        self.lblOficina.setStyleSheet(estilo_label)
        self.lblNombre.setStyleSheet(estilo_label)
        self.lblGuia.setStyleSheet(estilo_label)

        self.lblNombre.hide()
        self.lblGuia.hide()

        self.txtNombreRecibe.hide()
        self.txtGuia.hide()

        grid.addWidget(self.lblCiudad, 3, 0)
        grid.addWidget(self.lblOficina, 3, 1)
        grid.addWidget(self.lblNombre, 3, 2)
        grid.addWidget(self.lblGuia, 3, 3)

        grid.addWidget(self.cmbCiudad, 4, 0)
        grid.addWidget(self.cmbOficina, 4, 1)
        grid.addWidget(self.txtNombreRecibe, 4, 2)
        grid.addWidget(self.txtGuia, 4, 3)

       

        layout.addLayout(grid)

        layout.setContentsMargins(5, 5, 5, 5)
        layout.setSpacing(5)

        

        # =========================
        # OBSERVACION
        # =========================


        lblObs = QLabel("Observación")
        lblObs.setFixedHeight(25)

        self.txtObservacion = QTextEdit()
        self.txtObservacion.setFixedHeight(60)

        lblObs.setStyleSheet(estilo_label)
        layout.addSpacing(15)
        layout.addWidget(lblObs)
        

        layout.addWidget(self.txtObservacion)

        self.txtObservacion.setSizePolicy(
        self.txtObservacion.sizePolicy().horizontalPolicy(),
        self.txtObservacion.sizePolicy().Policy.Fixed
        )

        # =========================
        # BOTON
        # =========================

        self.btnGuardar = QPushButton(
            "💾 Guardar Movimiento"
        )

        self.btnGuardar.setMinimumHeight(45)

        self.btnGuardar.setStyleSheet("""
            QPushButton{
                background:#198754;
                color:white;
                border:none;
                border-radius:8px;
                font-size:16px;
                font-weight:bold;
                padding:10px;
            }

            QPushButton:hover{
                background:#157347;
            }
        """)

        self.btnNuevo.setMinimumHeight(45)

        self.btnNuevo.setStyleSheet("""
            QPushButton{
                background:#0D6EFD;
                color:white;
                border:none;
                border-radius:8px;
                font-size:16px;
                font-weight:bold;
                padding:10px;
            }

            QPushButton:hover{
                background:#0B5ED7;
            }
        """)

        self.btnGuardar.clicked.connect(
            self.guardar_movimiento
        )

        self.btnNuevo.clicked.connect(
            self.limpiar_formulario
        )

        filaBoton = QHBoxLayout()

        filaBoton.addWidget(self.btnGuardar)
        filaBoton.addWidget(self.btnNuevo)
        filaBoton.addStretch()
        layout.addSpacing(15)
        layout.addLayout(filaBoton)

        layout.setStretchFactor(grid, 0)
        layout.setStretchFactor(self.txtObservacion, 0)

        layout.addStretch()
        self.setLayout(layout)

        self.cmbCiudad.currentIndexChanged.connect(
            self.cargar_oficinas
        )

        self.cmbActivo.currentIndexChanged.connect(
            self.validar_activo
        )

        self.cmbActivo.currentIndexChanged.connect(
            self.mostrar_detalle_activo
        )
 
    def headers(self):
 
        return {
            "Authorization": f"Bearer {config.TOKEN}",
            "Accept": "application/json"
        }
    def limpiar_formulario(self):

        self.cmbActivo.setCurrentIndex(0)
        self.cmbMovimiento.setCurrentIndex(0)
        self.cmbCiudad.setCurrentIndex(0)

        self.cmbOficina.clear()
        self.cmbOficina.addItem(
            "Seleccione una oficina",
            None
        )

        self.txtNombreRecibe.clear()
        self.txtGuia.clear()
        self.txtObservacion.clear()

        self.fecha.setDate(QDate.currentDate())

        self.cardActivo.hide()
        self.cardMarca.hide()
        self.cardSerial.hide()
        self.cardModelo.hide()
        self.cardUltimoMov.hide()

        self.lblNombre.hide()
        self.lblGuia.hide()

        self.txtNombreRecibe.hide()
        self.txtGuia.hide()

    def guardar_movimiento(self):

        if not self.validar_campos():
            return

        try:

            activo = self.cmbActivo.currentData()

            datos = {
                "activo_id": activo["id"],
                "tipo_movimiento": self.cmbMovimiento.currentData(),
                "fecha_movimiento": self.fecha.date().toString("yyyy-MM-dd"),
                "observacion": self.txtObservacion.toPlainText().strip()
            }

            movimiento = self.cmbMovimiento.currentText().upper()

            if movimiento == "ENTREGADO/ENVIADO":

                datos["ciudad"] = self.cmbCiudad.currentData()
                datos["oficina"] = self.cmbOficina.currentData()

            if movimiento in [
                "RECIBIDO",
                "ENTREGADO/ENVIADO"
            ]:

                datos["nombrere"] = (
                    self.txtNombreRecibe.text().strip()
                )

                datos["guia"] = (
                    self.txtGuia.text().strip()
                )

            r = requests.post(
                "https://activos.susoftware.net/api/movimientos",
                json=datos,
                headers=self.headers(),
                timeout=30
            )

            resultado = r.json()

            if r.ok:

                QMessageBox.information(
                    self,
                    "MOV",
                    resultado.get(
                        "message",
                        "Movimiento registrado correctamente."
                    )
                )

                self.cargar_activos()
                self.limpiar_formulario()

            else:

                if "message" in resultado:

                    QMessageBox.warning(
                        self,
                        "MOV",
                        resultado["message"]
                    )

                else:

                    QMessageBox.warning(
                        self,
                        "MOV",
                        str(resultado)
                    )

        except Exception as e:

            QMessageBox.critical(
                self,
                "MOV",
                str(e)
            )
    def validar_campos(self):

        if self.cmbActivo.currentData() is None:

            QMessageBox.warning(
                self,
                "MOV",
                "Seleccione un activo."
            )
            return False

        if self.cmbMovimiento.currentData() is None:

            QMessageBox.warning(
                self,
                "MOV",
                "Seleccione un tipo de movimiento."
            )
            return False

        if self.cmbCiudad.currentData() is None:

            QMessageBox.warning(
                self,
                "MOV",
                "Seleccione una ciudad."
            )
            return False

        if self.cmbOficina.currentData() is None:

            QMessageBox.warning(
                self,
                "MOV",
                "Seleccione una oficina."
            )
            return False

        movimiento = self.cmbMovimiento.currentText().upper()

        if movimiento in ["RECIBIDO", "ENTREGADO/ENVIADO"]:

            if not self.txtNombreRecibe.text().strip():

                QMessageBox.warning(
                    self,
                    "MOV",
                    "Debe ingresar el nombre de quien recibe."
                )

                self.txtNombreRecibe.setFocus()
                return False

            if not self.txtGuia.text().strip():

                QMessageBox.warning(
                    self,
                    "MOV",
                    "Debe ingresar el número de guía."
                )

                self.txtGuia.setFocus()
                return False

        # Observación obligatoria para todos los movimientos
        if not self.txtObservacion.toPlainText().strip():

            QMessageBox.warning(
                self,
                "MOV",
                "Debe ingresar una observación."
            )

            self.txtObservacion.setFocus()
            return False

        return True



    def cambiar_visibilidad_campos(self):

        movimiento = self.cmbMovimiento.currentText().upper()

        mostrar = movimiento in [
            "RECIBIDO",
            "ENTREGADO/ENVIADO"
        ]

        self.lblNombre.setVisible(mostrar)
        self.lblGuia.setVisible(mostrar)

        self.txtNombreRecibe.setVisible(mostrar)
        self.txtGuia.setVisible(mostrar)

    def validar_movimiento(self):

        id_movimiento = self.cmbMovimiento.currentData()

        if id_movimiento is None:
            return

        ultimo_mov = getattr(self, "ultimo_mov", None)

        # Solo validar para estos movimientos
        if id_movimiento not in [5, 6]:
            return

        if ultimo_mov == id_movimiento:

            QMessageBox.warning(
                self,
                "Movimiento no permitido",
                "Este activo ya tiene registrado este movimiento."
            )

            self.cmbMovimiento.setCurrentIndex(0)


    def mostrar_detalle_activo(self):

        dato = self.cmbActivo.currentData()

        if not dato:
            return
        
        try:

            activo_id = dato["id"]

            r = requests.get(
                f"https://activos.susoftware.net/api/activo/{activo_id}",
                headers=self.headers(),
                timeout=20
            )

            activo = r.json()
            #print(activo)

            self.ultimo_mov = activo.get("ultimo_mov")
           
           

            self.cardActivo.setText(
                f"📦 ACTIVO\n\n{activo.get('tipo_nombre','-')}"
            )

            self.cardMarca.setText(
                f"🏷 MARCA\n\n{activo.get('marca','-')}"
            )

            self.cardSerial.setText(
                f"🖥 SERIAL\n\n{activo.get('serial_sn','-')}"
            )

            self.cardModelo.setText(
                f"📦 MODELO\n\n{activo.get('modelo','-')}"
            )

            self.cardModelo.setText(
                f"📦 MODELO\n\n{activo.get('modelo','-')}"
            )

            self.cardUltimoMov.setText(
                f"🔄 ÚLTIMO MOVIMIENTO\n\n{activo.get('ultimo_movimiento_nombre','-')}"
            )

            self.cardActivo.show()
            self.cardMarca.show()
            self.cardSerial.show()
            self.cardModelo.show()
            self.cardUltimoMov.show()

        except Exception as e:

            print("ERROR:", e)
 
    def cargar_activos(self):
 
        try:
 
            r = requests.get(
                "https://activos.susoftware.net/api/activos-desktop",
                headers=self.headers(),
                timeout=20
            )
 
            activos = sorted(
                r.json(),
                key=lambda x: (x.get("rpm") or "").upper()
            )
 
            self.cmbActivo.clear()
 
            self.cmbActivo.addItem(
                "Seleccione un activo",
                None
            )
 
            for activo in activos:
 
                estado = activo.get("estado", 1)
 
                texto = activo["rpm"]
 
                if estado == 0:
                    texto = f'{activo["rpm"]} ⛔ DE BAJA'
 
                self.cmbActivo.addItem(
                    texto,
                    {
                        "id": activo["idact"],
                        "estado": estado
                    }
                )
 
                indice = self.cmbActivo.count() - 1
 
                if estado == 0:
 
                    self.cmbActivo.setItemData(
                        indice,
                        QColor("#808080"),
                        Qt.ItemDataRole.ForegroundRole
                    )
 
        except Exception as e:
 
            print("ERROR ACTIVOS:", str(e))
 
    def cargar_movimientos(self):
 
        try:
 
            r = requests.get(
                "https://activos.susoftware.net/api/movimientos",
                headers=self.headers(),
                timeout=20
            )
 
            datos = sorted(
                r.json(),
                key=lambda x: x["movimiento"].upper()
            )
 
            self.cmbMovimiento.clear()
 
            self.cmbMovimiento.addItem(
                "Seleccione un tipo",
                None
            )
 
            movimientos_ocultos = [
                "INVENTARIO/INICIAL",
                "MODIFICA/ACTIVO"
            ]

            for item in datos:

                if item["movimiento"].upper() in movimientos_ocultos:
                    continue

                self.cmbMovimiento.addItem(
                    item["movimiento"],
                    item["idmov"]
                )
 
        except Exception as e:
 
            print("ERROR MOVIMIENTOS:", str(e))
 
    def cargar_ciudades(self):
 
        try:
 
            r = requests.get(
                "https://activos.susoftware.net/api/ciudades",
                headers=self.headers(),
                timeout=20
            )
 
            ciudades = r.json()
 
            self.cmbCiudad.clear()
 
            self.cmbCiudad.addItem(
                "Seleccione una ciudad",
                None
            )
 
            for ciudad in ciudades:
 
                self.cmbCiudad.addItem(
                    ciudad["nombrec"],
                    ciudad["idciu"]
                )
 
        except Exception as e:
 
            print("ERROR CIUDADES:", str(e))
 
    def cargar_oficinas(self):
 
        try:
 
            idciu = self.cmbCiudad.currentData()
 
            if not idciu:
                return
 
            r = requests.get(
                f"https://activos.susoftware.net/api/oficinas/{idciu}",
                headers=self.headers(),
                timeout=20
            )
 
            oficinas = r.json()
 
            self.cmbOficina.clear()
 
            self.cmbOficina.addItem(
                "Seleccione una oficina",
                None
            )
 
            for oficina in oficinas:
 
                self.cmbOficina.addItem(
                    oficina["oficina"],
                    oficina["oidofi"]
                )
 
        except Exception as e:
 
            print("ERROR OFICINAS:", str(e))
 
    def validar_activo(self):
 
        dato = self.cmbActivo.currentData()
 
        if not dato:
            return
 
        if dato["estado"] == 0:
 
            QMessageBox.warning(
                self,
                "MOV",
                "Este activo se encuentra dado de baja y no admite movimientos."
            )
 
            self.cmbActivo.setCurrentIndex(0)
