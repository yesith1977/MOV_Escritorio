import requests
import traceback

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QIcon

from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox,
    QHBoxLayout,
    QVBoxLayout,
    QFrame
)

from dashboard import DashboardWindow
from PyQt6.QtGui import QIcon
from utils import resource_path


class LoginWindow(QWidget):

    def __init__(self):

        super().__init__()

        #self.setWindowIcon(
            #QIcon("assets/logo.ico")
        #)


        self.setWindowTitle(
            "Sistema de Gestión de Activos"
        )

        self.resize(1280, 720)

        self.setStyleSheet("""

        QWidget{
            background:#F3F4F6;
            font-family:'Segoe UI';
        }

        #panelIzquierdo{
            background:qlineargradient(
                x1:0,y1:0,
                x2:1,y2:1,
                stop:0 #0F274F,
                stop:1 #0B4A5F
            );
            border-radius:24px;
        }

        #panelDerecho{
            background:white;
            border-radius:24px;
            padding:20px;
        }

        QLabel{
            background:transparent;
        }

        QLineEdit{
            padding:10px;
            border:1px solid #D1D5DB;
            border-radius:10px;
            font-size:14px;
            min-height:16px;
        }

        QLineEdit:focus{
            border:2px solid #0EA37F;
        }

        QPushButton{
            background:#0EA37F;
            color:white;
            border:none;
            border-radius:10px;
            padding:12px;
            font-size:14px;
            font-weight:bold;
        }

        QPushButton:hover{
            background:#0B8C6A;
        }

        """)

        principal = QHBoxLayout()
        principal.setContentsMargins(
            20, 20, 20, 20
        )
        principal.setSpacing(20)

        # ==================================================
        # PANEL IZQUIERDO
        # ==================================================

        panelIzquierdo = QFrame()
        panelIzquierdo.setObjectName(
            "panelIzquierdo"
        )

        izquierda = QVBoxLayout()

        #cabecera = QHBoxLayout()

        #tarjetaLogo = QFrame()

        #tarjetaLogo.setFixedSize(
            #110,
            #110
        #)

        #tarjetaLogo.setStyleSheet("""
            #background:white;
            #border-radius:15px;
        #""")

        layoutLogo = QVBoxLayout()

        #logo = QLabel()

        #pixmap = QPixmap(
            #resource_path("assets/logo.png")
        #)

        #logo.setPixmap(
            #pixmap.scaledToWidth(85)
        #)

        #logo.setAlignment(
            #Qt.AlignmentFlag.AlignCenter
        #)

        #layoutLogo.addWidget(logo)

        #tarjetaLogo.setLayout(layoutLogo)

        nombreSistema = QLabel(
            "Gestión de Activos"
        )

        nombreSistema.setStyleSheet("""
            color:white;
            font-size:20px;
            font-weight:600;
        """)

        #(tarjetaLogo)
        #cabecera.addSpacing(10)
        #cabecera.addWidget(nombreSistema)
        #cabecera.addStretch()

        subtitulo = QLabel(
            "CONTROL INTELIGENTE DE ACTIVOS"
        )

        subtitulo.setStyleSheet("""
            color:#16F2C0;
            font-size:12px;
            font-weight:bold;
        """)

        titulo = QLabel(
            "Todo lo que tu empresa\n"
            "tiene. En un solo lugar."
        )

        titulo.setWordWrap(True)

        titulo.setStyleSheet("""
            color:white;
            font-size:28px;
            font-weight:700;
        """)

        descripcion = QLabel(
            "Administra equipos, ubicaciones y movimientos.\n"
            "Tu inventario siempre bajo control."
        )

        descripcion.setWordWrap(True)

        descripcion.setStyleSheet("""
            color:#D9E3F0;
            font-size:14px;
        """)

        tarjetaInfo = QFrame()

        tarjetaInfo.setStyleSheet("""
            background:#27436B;
            border-radius:18px;
            padding:8px;
        """)

        tarjetaLayout = QVBoxLayout()

        encabezado = QLabel(
            "● Inventario General Acceso protegido"
        )

        encabezado.setStyleSheet("""
            color:white;
            font-size:12px;
        """)

        equipos = QLabel(
            "📦 Equipos\nInformación organizada"
        )

        ubicaciones = QLabel(
            "🏢 Ubicaciones\nTodo en su lugar"
        )

        movimientos = QLabel(
            "🔄 Movimientos\nTrazabilidad clara"
        )

        for item in [equipos, ubicaciones, movimientos]:
            item.setStyleSheet("""
                background:#35517A;
                color:white;
                border-radius:10px;
                padding:10px;
            """)
            tarjetaLayout.addWidget(item)

        tarjetaLayout.insertWidget(
            0,
            encabezado
        )

        tarjetaInfo.setLayout(
            tarjetaLayout
        )

        footer = QLabel(
            "Plataforma de control interno · Acceso seguro"
        )

        footer.setStyleSheet("""
            color:#D1D5DB;
            font-size:12px;
        """)

        #izquierda.addLayout(cabecera)
        izquierda.addSpacing(15)
        izquierda.addWidget(subtitulo)
        izquierda.addWidget(titulo)
        izquierda.addWidget(descripcion)
        izquierda.addSpacing(15)
        izquierda.addWidget(tarjetaInfo)
        izquierda.addStretch()
        izquierda.addWidget(footer)

        panelIzquierdo.setLayout(
            izquierda
        )

        # ==================================================
        # PANEL DERECHO
        # ==================================================

        panelDerecho = QFrame()
        panelDerecho.setObjectName(
            "panelDerecho"
        )

        panelDerecho.setFixedSize(
            420,
            380
        )

        derecha = QVBoxLayout()

        lblBienvenido = QLabel(
            "BIENVENIDO"
        )

        lblBienvenido.setStyleSheet("""
            color:#0EA37F;
            font-size:12px;
            font-weight:bold;
        """)

        lblLogin = QLabel(
            "Inicia sesión"
        )

        lblLogin.setStyleSheet("""
            color:#111827;
            font-size:24px;
            font-weight:700;
        """)

        lblCorreo = QLabel(
            "Correo electrónico"
        )

        self.txtEmail = QLineEdit()

        lblPassword = QLabel(
            "Contraseña"
        )

        self.txtPassword = QLineEdit()
        self.txtPassword.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        self.btnLogin = QPushButton(
            "Entrar al sistema"
        )

        self.btnLogin.clicked.connect(
            self.login
        )

        derecha.addWidget(lblBienvenido)
        derecha.addWidget(lblLogin)

        derecha.addSpacing(10)

        derecha.addWidget(lblCorreo)
        derecha.addWidget(self.txtEmail)

        derecha.addSpacing(10)

        derecha.addWidget(lblPassword)
        derecha.addWidget(self.txtPassword)

        derecha.addSpacing(20)

        derecha.addWidget(self.btnLogin)

        panelDerecho.setLayout(
            derecha
        )

        contenedorDerecho = QVBoxLayout()

        contenedorDerecho.addStretch()

        contenedorDerecho.addWidget(
            panelDerecho,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        contenedorDerecho.addStretch()

        principal.addWidget(
            panelIzquierdo,
            7
        )

        principal.addLayout(
            contenedorDerecho,
            3
        )

        self.setLayout(principal)

    def login(self):

        email = self.txtEmail.text().strip()
        password = self.txtPassword.text().strip()

        if not email:
            QMessageBox.warning(
                self,
                "Validación",
                "Ingrese el correo."
            )
            return

        if not password:
            QMessageBox.warning(
                self,
                "Validación",
                "Ingrese la contraseña."
            )
            return

        try:

            respuesta = requests.post(
                "https://activos.susoftware.net/api/login",
                json={
                    "email": email,
                    "password": password
                },
                timeout=10
            )

            resultado = respuesta.json()

            if resultado.get("success"):

                import config

                config.TOKEN = resultado.get("token")

                nombre = resultado.get(
                    "nombre",
                    "Usuario"
                )

                #print("TOKEN LOGIN:", config.TOKEN)

                self.dashboard = DashboardWindow(
                    nombre
                )

                self.dashboard.show()
                self.close()

            else:

                QMessageBox.warning(
                    self,
                    "Acceso denegado",
                    resultado.get(
                        "message",
                        "Usuario o contraseña incorrectos."
                    )
                )
        except Exception as e:
            print(traceback.format_exc())
            QMessageBox.critical(
                self,
                "Error",
                str(e)
            )