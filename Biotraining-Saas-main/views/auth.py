import flet as ft
from sqlalchemy.orm import Session
from models.user import User
from config.database import get_db

class AuthView:
    def __init__(self, page: ft.Page):
        self.page = page
        self.db: Session = next(get_db())

    def login(self, e):
        email = self.email_input.value
        password = self.password_input.value
        
        if not email or not password:
            self.page.snack_bar = ft.SnackBar(ft.Text("Por favor completa todos los campos"), bgcolor=ft.colors.RED_400)
            self.page.snack_bar.open = True
            self.page.update()
            return

        user = self.db.query(User).filter(User.email == email).first()
        
        if user and user.verify_password(password):
            # Login Success
            self.page.client_storage.set("user_id", user.id)
            self.page.client_storage.set("user_name", user.full_name)
            self.page.snack_bar = ft.SnackBar(ft.Text(f"¡Bienvenido de nuevo, {user.full_name}!"), bgcolor=ft.colors.GREEN_400)
            self.page.snack_bar.open = True
            self.page.go("/dashboard")
        else:
            # Login Failed
            self.page.snack_bar = ft.SnackBar(ft.Text("Credenciales incorrectas"), bgcolor=ft.colors.RED_400)
            self.page.snack_bar.open = True
            self.page.update()

    def register(self, e):
        company = self.company_input.value
        name = self.name_input.value
        email = self.reg_email_input.value
        password = self.reg_password_input.value
        
        if not all([company, name, email, password]):
            self.page.snack_bar = ft.SnackBar(ft.Text("Todos los campos son obligatorios"), bgcolor=ft.colors.RED_400)
            self.page.snack_bar.open = True
            self.page.update()
            return

        # Check if user exists
        existing_user = self.db.query(User).filter(User.email == email).first()
        if existing_user:
            self.page.snack_bar = ft.SnackBar(ft.Text("El email ya está registrado"), bgcolor=ft.colors.RED_400)
            self.page.snack_bar.open = True
            self.page.update()
            return

        # Create user
        new_user = User(
            email=email,
            full_name=name,
            company_name=company,
            plan_type="trial"
        )
        new_user.set_password(password)
        
        try:
            self.db.add(new_user)
            self.db.commit()
            self.db.refresh(new_user)
            
            # Auto login
            self.page.client_storage.set("user_id", new_user.id)
            self.page.client_storage.set("user_name", new_user.full_name)
            
            self.page.snack_bar = ft.SnackBar(ft.Text("¡Cuenta creada exitosamente!"), bgcolor=ft.colors.GREEN_400)
            self.page.snack_bar.open = True
            self.page.go("/dashboard")
            
        except Exception as ex:
            self.db.rollback()
            self.page.snack_bar = ft.SnackBar(ft.Text(f"Error al crear cuenta: {str(ex)}"), bgcolor=ft.colors.RED_400)
            self.page.snack_bar.open = True
            self.page.update()

    def build_login_view(self):
        self.email_input = ft.TextField(label="Email Corporativo", width=300, border_color=ft.colors.GREY_700, bgcolor=ft.colors.with_opacity(0.1, ft.colors.WHITE))
        self.password_input = ft.TextField(label="Contraseña", password=True, can_reveal_password=True, width=300, border_color=ft.colors.GREY_700, bgcolor=ft.colors.with_opacity(0.1, ft.colors.WHITE))
        
        return ft.View(
            "/login",
            controls=[
                ft.Row([
                    # Left side (Branding)
                    ft.Container(
                        content=ft.Column([
                            ft.Image(src="static/images/logo.png", width=100),
                            ft.Text("BioTraining", size=40, weight="bold", color=ft.colors.WHITE),
                            ft.Text("Automatización Inteligente", size=20, color=ft.colors.CYAN_400),
                        ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                        expand=1, bgcolor="#0dffffff",
                    ),
                    # Right side (Form)
                    ft.Container(
                        content=ft.Column([
                            ft.Text("Iniciar Sesión", size=32, weight="bold", color=ft.colors.WHITE),
                            ft.Container(height=20),
                            self.email_input,
                            self.password_input,
                            ft.Container(height=10),
                            ft.ElevatedButton(
                                "Entrar al Dashboard",
                                on_click=self.login,
                                style=ft.ButtonStyle(bgcolor=ft.colors.CYAN_600, color=ft.colors.WHITE, padding=20)
                            ),
                            ft.Container(height=20),
                            ft.TextButton("¿No tienes cuenta? Regístrate gratis", on_click=lambda _: self.page.go("/register"))
                        ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                        expand=1,
                    )
                ], expand=True)
            ],
            bgcolor="#0A0A0A", padding=0
        )

    def build_register_view(self):
        self.company_input = ft.TextField(label="Nombre de tu Empresa", width=300, border_color=ft.colors.GREY_700, bgcolor=ft.colors.with_opacity(0.1, ft.colors.WHITE))
        self.name_input = ft.TextField(label="Tu Nombre Completo", width=300, border_color=ft.colors.GREY_700, bgcolor=ft.colors.with_opacity(0.1, ft.colors.WHITE))
        self.reg_email_input = ft.TextField(label="Email Corporativo", width=300, border_color=ft.colors.GREY_700, bgcolor=ft.colors.with_opacity(0.1, ft.colors.WHITE))
        self.reg_password_input = ft.TextField(label="Contraseña", password=True, can_reveal_password=True, width=300, border_color=ft.colors.GREY_700, bgcolor=ft.colors.with_opacity(0.1, ft.colors.WHITE))

        return ft.View(
            "/register",
            controls=[
                ft.Row([
                    # Left side (Form)
                    ft.Container(
                        content=ft.Column([
                            ft.Text("Crear Cuenta Gratis", size=32, weight="bold", color=ft.colors.WHITE),
                            ft.Text("Prueba de 14 días • Sin tarjeta de crédito", color=ft.colors.GREY_500),
                            ft.Container(height=20),
                            self.company_input,
                            self.name_input,
                            self.reg_email_input,
                            self.reg_password_input,
                            ft.Container(height=20),
                            ft.ElevatedButton(
                                "Comenzar Prueba Gratis",
                                on_click=self.register,
                                style=ft.ButtonStyle(bgcolor=ft.colors.CYAN_600, color=ft.Colors.WHITE, padding=20),
                                width=300
                            ),
                            ft.Container(height=20),
                            ft.TextButton("¿Ya tienes cuenta? Iniciar Sesión", on_click=lambda _: self.page.go("/login"))
                        ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                        expand=1,
                    ),
                    # Right side (Benefits)
                    ft.Container(
                        content=ft.Column([
                            ft.Icon(ft.icons.ROCKET_LAUNCH, size=60, color=ft.colors.CYAN_400),
                            ft.Text("Potencia tu Marketing", size=30, weight="bold", color=ft.colors.WHITE),
                            ft.Container(height=20),
                            ft.Column([
                                ft.Row([ft.Icon(ft.icons.CHECK, color=ft.colors.GREEN_400), ft.Text("Automatización de Emails", color=ft.colors.WHITE)]),
                                ft.Row([ft.Icon(ft.icons.CHECK, color=ft.colors.GREEN_400), ft.Text("Integración con n8n", color=ft.colors.WHITE)]),
                                ft.Row([ft.Icon(ft.icons.CHECK, color=ft.colors.GREEN_400), ft.Text("Analítica Avanzada", color=ft.colors.WHITE)]),
                                ft.Row([ft.Icon(ft.icons.CHECK, color=ft.colors.GREEN_400), ft.Text("Soporte Prioritario", color=ft.colors.WHITE)]),
                            ], spacing=15)
                        ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                        expand=1, bgcolor="#0dffffff",
                    )
                ], expand=True)
            ],
            bgcolor="#0A0A0A", padding=0
        )
