import flet as ft
from datetime import datetime

# Simple Translation Helper (Duplicated to avoid complex deps for now)
TRANSLATIONS = {
    "es": {
        "nav_services": "Servicios",
        "dashboard_welcome": "¡Bienvenido, {user}!",
        "dashboard_update": "Última actualización",
        "dashboard_new_campaign": "Nueva Campaña",
        "metric_sent": "Emails Enviados",
        "metric_open": "Tasa de Apertura",
        "metric_conv": "Conversiones",
        "metric_roi": "ROI",
    }
}

def t(key):
    return TRANSLATIONS["es"].get(key, key)

class DashboardView:
    def __init__(self, page: ft.Page):
        self.page = page

    def build_nav_item(self, icon, label, active=False):
        return ft.Container(
            content=ft.Row([ft.Icon(icon, size=20, color=ft.Colors.CYAN_400 if active else ft.Colors.GREY_500), ft.Text(label, color=ft.Colors.WHITE if active else ft.Colors.GREY_500)], spacing=15),
            padding=15, bgcolor="#1a00ffff" if active else None, border_radius=10,
        )

    def build_metric(self, value, title, change, icon, color):
        return ft.Container(
            content=ft.Column([
                ft.Row([ft.Icon(icon, color=color), ft.Text(change, color=ft.Colors.GREEN_400, weight=ft.FontWeight.BOLD)]),
                ft.Text(value, size=32, weight=ft.FontWeight.BOLD),
                ft.Text(title, color=ft.Colors.GREY_500),
            ]),
            bgcolor="#1A1A1A", padding=20, border_radius=15, width=250,
        )

    def logout(self, e):
        self.page.client_storage.remove("user_id")
        self.page.client_storage.remove("user_name")
        self.page.go("/")

    def build(self):
        user_name = self.page.client_storage.get("user_name") or "Usuario"
        welcome_text = t("dashboard_welcome").format(user=user_name)

        return ft.View(
            "/dashboard",
            controls=[
                ft.Row([
                    # Sidebar
                    ft.Container(
                        content=ft.Column([
                            ft.Container(
                                content=ft.Row([
                                    ft.Image(src="static/images/logo.png", width=40, height=40, fit=ft.ImageFit.CONTAIN),
                                    ft.Text("BioTraining", size=20, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                                ], spacing=10),
                                padding=20,
                            ),
                            ft.Divider(color=ft.Colors.with_opacity(0.1, ft.Colors.WHITE)),
                            ft.Container(height=20),
                            self.build_nav_item(ft.icons.DASHBOARD, "Dashboard", True),
                            self.build_nav_item(ft.icons.CAMPAIGN, t("nav_services"), False),
                            ft.Container(expand=True),
                            ft.IconButton(ft.icons.LOGOUT, icon_color=ft.Colors.GREY_500, on_click=self.logout, tooltip="Cerrar Sesión"),
                        ]),
                        width=250, bgcolor="#0dffffff",
                    ),
                    # Main
                    ft.Container(
                        content=ft.Column([
                            ft.Row([
                                ft.Column([
                                    ft.Text(welcome_text, size=32, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                                    ft.Text(f"{t('dashboard_update')}: {datetime.now().strftime('%d/%m/%Y %H:%M')}", size=14, color=ft.Colors.GREY_500),
                                ], spacing=5),
                                ft.Container(expand=True),
                                ft.ElevatedButton(t("dashboard_new_campaign"), ft.icons.ADD, style=ft.ButtonStyle(bgcolor=ft.Colors.CYAN_600, color=ft.Colors.WHITE)),
                            ]),
                            ft.Container(height=20),
                            ft.Row([
                                self.build_metric("12,458", t("metric_sent"), "+23%", ft.icons.EMAIL, ft.Colors.BLUE_400),
                                self.build_metric("34.2%", t("metric_open"), "+5.3%", ft.icons.OPEN_IN_NEW, ft.Colors.GREEN_400),
                                self.build_metric("847", t("metric_conv"), "+12%", ft.icons.TRENDING_UP, ft.Colors.PURPLE_400),
                                self.build_metric("342%", t("metric_roi"), "+18%", ft.icons.ATTACH_MONEY, ft.Colors.YELLOW_600),
                            ], spacing=20, wrap=True),
                        ]),
                        expand=True, padding=30,
                    ),
                ], expand=True),
            ],
            bgcolor="#0A0A0A", padding=0,
        )
