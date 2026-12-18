import requests
import config
from PyQt6.QtCore import Qt

from datetime import datetime
from activos import ActivosView
from movimientos import MovimientosView
from PyQt6.QtCore import QThread

from PyQt6.QtWidgets import (
    QWidget,
    QPushButton,
    QLabel,
    QHBoxLayout,
    QVBoxLayout,
    QFrame,
    QGridLayout,
    QStackedWidget,
    QMessageBox,
)

class LogoutWorker(QThread):

    def __init__(self, token):
        super().__init__()
        self.token = token
        self.revocado = False

    def run(self):
        try:
            respuesta = requests.post(
                "https://activos.susoftware.net/api/logout",
                headers={
                    "Authorization": f"Bearer {self.token}",
                    "Accept": "application/json"
                },
                timeout=5
            )

            self.revocado = respuesta.status_code == 200

        except requests.RequestException:
            self.revocado = False

class DashboardWindow(QWidget):

    def __init__(self, usuario="Usuario"):

        super().__init__()

        self.usuario = usuario

        self.setWindowTitle("MOV Desktop")

        self.resize(1450, 850)

        self.setStyleSheet("""

        QWidget{
            background:white;
            font-family:'Segoe UI';
        }

        QPushButton{
            background:#2F3640;
            color:white;
            border:none;
            border-radius:10px;
            padding:12px;
            text-align:left;
            font-size:14px;
        }

        QPushButton:hover{
            background:#40739E;
        }

        #sidebar{
            background:white;
            border-radius:15px;
        }

        QLabel{
            background:transparent;
        }

        """)

        principal = QHBoxLayout()

        # ====================================
        # SIDEBAR
        # ====================================

        panelSidebar = QFrame()
        panelSidebar.setObjectName("sidebar")
        panelSidebar.setMaximumWidth(260)

        sidebar = QVBoxLayout()

        titulo = QLabel("")

        titulo.setStyleSheet("""
        font-size:30px;
        font-weight:bold;
        color:#0F274F;
        """)

        sidebar.addWidget(titulo)

        self.btnDashboard = QPushButton("🏠 Dashboard")
        self.btnActivos = QPushButton("📦 Activos")
        self.btnMovimientos = QPushButton("🔄 Movimientos")
        self.btnActualizar = QPushButton("🔄 Actualizar")

        self.btnActualizar.setStyleSheet("""
            QPushButton{
                background:#2563EB;
                color:white;
                border:none;
                border-radius:10px;
                padding:12px;
                text-align:left;
                font-size:14px;
                font-weight:bold;
            }

            QPushButton:hover{
                background:#1D4ED8;
            }
            """)
        #self.btnOficinas = QPushButton("🏢 Oficinas")
        #self.btnCiudades = QPushButton("🌎 Ciudades")
        #self.btnUsuarios = QPushButton("👥 Usuarios")
        #self.btnReportes = QPushButton("📊 Reportes")
        #self.btnConfiguracion = QPushButton("⚙ Configuración")

        sidebar.addWidget(self.btnDashboard)
        sidebar.addWidget(self.btnActivos)
        sidebar.addWidget(self.btnMovimientos)
        sidebar.addWidget(self.btnActualizar)
        #sidebar.addWidget(self.btnOficinas)
        #sidebar.addWidget(self.btnCiudades)
        #sidebar.addWidget(self.btnUsuarios)
        #sidebar.addWidget(self.btnReportes)
        #sidebar.addWidget(self.btnConfiguracion)

        self.btnActivos.clicked.connect(
        self.mostrar_activos
        )

        self.btnMovimientos.clicked.connect(
        self.mostrar_movimientos
        )

        self.btnDashboard.clicked.connect(
        self.mostrar_dashboard
        )

        self.btnActualizar.clicked.connect(
            self.actualizar_datos
        )

        btnSalir = QPushButton("🚪 Cerrar Sesión")

        btnSalir.setStyleSheet("""
        background:#DC3545;
        color:white;
        border:none;
        border-radius:10px;
        padding:12px;
        text-align:left;
        font-size:14px;
        font-weight:bold;
        """)

        btnSalir.clicked.connect(
            self.cerrar_sesion
        )

        sidebar.addWidget(btnSalir)

        sidebar.addStretch()

        # ====================================
        # TARJETA USUARIO
        # ====================================

        cardUsuario = QFrame()

        cardUsuario.setStyleSheet("""
        background:#2e7568;
        border-radius:15px;
        padding:4px;
        """)

        usuarioLayout = QVBoxLayout()

        infoUsuario = QFrame()

        infoUsuario.setStyleSheet("""
        background:#000000;
        border-radius:10px;
        padding:8px;
        """)

        usuarioLayout = QVBoxLayout()

        lblUsuario = QLabel(
            f"👤 {self.usuario}"
        )

        lblUsuario.setStyleSheet("""
        color:white;
        font-size:14px;
        font-weight:bold;
        background:transparent;
        """)

        lblFecha = QLabel(
            f"📅 {datetime.now().strftime('%d/%m/%Y')}"
        )

        lblFecha.setStyleSheet("""
        color:white;
        font-size:13px;
        background:transparent;
        """)

        usuarioLayout.addWidget(lblUsuario)
        usuarioLayout.addWidget(lblFecha)

        cardUsuario.setLayout(usuarioLayout)

        sidebar.addWidget(cardUsuario)
        

        panelSidebar.setLayout(sidebar)

        # ====================================
        # CONTENIDO
        # ====================================

        panelContenido = QFrame()
        contenido = QVBoxLayout()
        contenido.setContentsMargins(0, 0, 0, 0)
        contenido.setSpacing(0)

        # STACK DE VISTAS
        self.stack = QStackedWidget()

        # PAGINA DASHBOARD
        self.paginaDashboard = QWidget()
        layoutDashboard = QVBoxLayout()

        layoutDashboard.setContentsMargins(10, 10, 10, 10)
        layoutDashboard.setSpacing(10)
        layoutDashboard.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.paginaDashboard.setLayout(
            layoutDashboard
        )

        # PAGINA ACTIVOS
        self.paginaActivos = ActivosView()
        self.paginaMovimientos = MovimientosView()

        # REGISTRAR PAGINAS
        self.stack.addWidget(
            self.paginaDashboard
        )

        self.stack.addWidget(
            self.paginaActivos
        )

        self.stack.addWidget(
        self.paginaMovimientos
        )

        tituloDashboard = QLabel(
            "Dashboard"
        )

        tituloDashboard.setStyleSheet("""
        font-size:30px;
        font-weight:bold;
        color:#1F2937;
        """)

        layoutDashboard.addWidget(tituloDashboard)

        grid = QGridLayout()

        self.cpuActivos = QLabel("0")
        self.cpuInactivos = QLabel("0")

        self.monitorActivos = QLabel("0")
        self.monitorInactivos = QLabel("0")

        self.telefonoActivos = QLabel("0")
        self.telefonoInactivos = QLabel("0")

        self.portatilActivos = QLabel("0")
        self.portatilInactivos = QLabel("0")

        grid.addWidget(
            self.crear_tarjeta(
                "🖥 Cpu",
                "#1E6BE3",
                self.cpuActivos,
                self.cpuInactivos
            ),
            0,
            0
        )

        grid.addWidget(
            self.crear_tarjeta(
                "🖥 Monitores",
                "#1C8D4D",
                self.monitorActivos,
                self.monitorInactivos
            ),
            0,
            1
        )

        grid.addWidget(
            self.crear_tarjeta(
                "📱 Telefonos",
                "#DC3545",
                self.telefonoActivos,
                self.telefonoInactivos
            ),
            0,
            2
        )

        grid.addWidget(
            self.crear_tarjeta(
                "💻 Portatiles",
                "#6C757D",
                self.portatilActivos,
                self.portatilInactivos
            ),
            0,
            3
        )

        layoutDashboard.addLayout(grid)

        self.lblEstado = QLabel(
            "Conectando al servidor..."
        )

        layoutDashboard.addWidget(self.lblEstado)

        #contenido.addStretch()

        contenido.addWidget(self.stack)
        self.stack.setContentsMargins(0, 0, 0, 0)
        contenido.setAlignment(self.stack, Qt.AlignmentFlag.AlignTop)

        panelContenido.setLayout(contenido)

        principal.addWidget(panelSidebar)
        principal.addWidget(panelContenido)

        self.setLayout(principal)

        self.cargar_dashboard()

    def actualizar_datos(self):

        self.paginaActivos.cargar_activos()

        self.paginaMovimientos.cargar_activos()
        self.paginaMovimientos.cargar_movimientos()
        self.paginaMovimientos.cargar_ciudades()

        QMessageBox.information(
            self,
            "MOV",
            "Datos actualizados correctamente."
        )

    def crear_tarjeta(
        self,
        titulo,
        color,
        lblActivos,
        lblInactivos
    ):

        card = QFrame()

        card.setStyleSheet(f"""
        background:{color};
        border-radius:10px;
        padding:3px;
        """)

        layout = QVBoxLayout()

        lblTitulo = QLabel(titulo)

        lblTitulo.setStyleSheet("""
        color:white;
        font-size:16px;
        font-weight:bold;
        """)

        txtActivos = QLabel("Activos")
        txtActivos.setStyleSheet("color:white;")

        txtInactivos = QLabel("Inactivos")
        txtInactivos.setStyleSheet("color:white;")

        lblActivos.setStyleSheet("""
        color:white;
        font-size:22px;
        font-weight:bold;
        """)

        lblInactivos.setStyleSheet("""
        color:white;
        font-size:22px;
        font-weight:bold;
        """)

        fila = QHBoxLayout()

        col1 = QVBoxLayout()
        col1.addWidget(txtActivos)
        col1.addWidget(lblActivos)

        col2 = QVBoxLayout()
        col2.addWidget(txtInactivos)
        col2.addWidget(lblInactivos)

        fila.addLayout(col1)
        fila.addLayout(col2)

        layout.addWidget(lblTitulo)
        layout.addSpacing(2)
        layout.addLayout(fila)

        card.setLayout(layout)

        return card

    def cargar_dashboard(self):

        try:

            headers = {
                "Authorization": f"Bearer {config.TOKEN}",
                "Accept": "application/json"
            }

            respuesta = requests.get(
                "https://activos.susoftware.net/api/dashboard",
                headers=headers,
                timeout=10
            )

            respuesta.raise_for_status()

            datos = respuesta.json()

            for item in datos:

                nombre = item["nombreti"]

                if nombre == "CPU":

                    self.cpuActivos.setText(
                        str(item["activos"])
                    )

                    self.cpuInactivos.setText(
                        str(item["inactivos"])
                    )

                elif nombre == "MONITOR":

                    self.monitorActivos.setText(
                        str(item["activos"])
                    )

                    self.monitorInactivos.setText(
                        str(item["inactivos"])
                    )

                elif nombre == "TELEFONO":

                    self.telefonoActivos.setText(
                        str(item["activos"])
                    )

                    self.telefonoInactivos.setText(
                        str(item["inactivos"])
                    )

                elif nombre == "PORTATIL":

                    self.portatilActivos.setText(
                        str(item["activos"])
                    )

                    self.portatilInactivos.setText(
                        str(item["inactivos"])
                    )

                    self.lblEstado.setText(
                "✅ Dashboard cargado"
            )

        except Exception as e:

            print("ERROR DASHBOARD:", str(e))

            self.lblEstado.setText(
                f"❌ {str(e)}"
            )

    def abrir_activos(self):

            self.ventana_activos = ActivosView()

            self.ventana_activos.show()

    def mostrar_activos(self):

        self.paginaActivos.limpiar_formulario()

        self.stack.setCurrentWidget(
        self.paginaActivos
    )

    def mostrar_movimientos(self):

        self.paginaMovimientos.limpiar_formulario()

        self.stack.setCurrentWidget(
            self.paginaMovimientos
        )

    def mostrar_dashboard(self):

        self.stack.setCurrentWidget(
        self.paginaDashboard
    )

    def cerrar_sesion(self):

        token = getattr(config, "TOKEN", None)

        if not token:
            self.finalizar_cierre_sesion()
            return

        self.logout_worker = LogoutWorker(token)

        self.logout_worker.finished.connect(
            self.finalizar_cierre_sesion
        )

        self.logout_worker.start()


    def finalizar_cierre_sesion(self):

        worker = getattr(self, "logout_worker", None)

        if worker is not None and not worker.revocado:
            QMessageBox.warning(
                self,
                "Aviso de seguridad",
                "La sesión se cerrará en este equipo, pero no se "
                "pudo confirmar la revocación del token en Laravel."
            )

        config.TOKEN = None

        from login import LoginWindow

        self.login = LoginWindow()
        self.login.show()

        self.close()