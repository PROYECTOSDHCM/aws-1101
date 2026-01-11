import flet as ft

# Translations (Simplified for now, ideal to move to a config/i18n.py)
TRANSLATIONS = {
    "es": {
        "nav_home": "Inicio",
        "nav_services": "Servicios",
        "nav_pricing": "Precios",
        "nav_login": "Iniciar Sesión",
        "nav_free_trial": "Prueba Gratis",
        "hero_badge": "Ahorra hasta 70% vs. HubSpot",
        "hero_title_1": "Automatiza tu Marketing Digital",
        "hero_title_2": "sin Código",
        "hero_subtitle": "Plataforma SaaS completa con IA para automatizar email marketing, redes sociales, lead nurturing y CRM. Integración nativa con n8n.",
        "hero_cta_start": "Empezar Gratis - 14 días",
        "hero_cta_demo": "Ver Dashboard Demo",
        "hero_social_proof": "Más de 100+ empresas confían en nosotros",
        "hero_no_card": "Sin tarjeta de crédito",
        "stats_campaigns": "Campañas Activas",
        "stats_emails": "Emails Enviados/día",
        "stats_uptime": "Uptime Garantizado",
        "stats_support": "Soporte Disponible",
        "cta_ready": "¿Listo para automatizar tu marketing?",
        "cta_join": "Únete a más de 100 empresas que ya están creciendo con BioTraining",
        "cta_button": "Empezar Gratis - 14 días de prueba",
        "footer_rights": "© 2026 BioTraining Consultores",
        "footer_terms": "Términos",
        "footer_privacy": "Privacidad",
        "footer_contact": "Contacto",
    }
}

def t(key):
    return TRANSLATIONS["es"].get(key, key)

class LandingView:
    def __init__(self, page: ft.Page):
        self.page = page

    def build_navbar(self):
        return ft.Container(
            content=ft.Row([
                ft.Row([
                    ft.Image(src="static/images/logo.png", width=40, height=40, fit=ft.ImageFit.CONTAIN),
                    ft.Text("BioTraining", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                ], spacing=10),
                ft.Container(expand=True),
                ft.Row([
                    ft.TextButton(t("nav_home"), on_click=lambda _: self.page.go("/"), style=ft.ButtonStyle(color=ft.Colors.WHITE)),
                    ft.TextButton(t("nav_services"), style=ft.ButtonStyle(color=ft.Colors.WHITE)),
                    ft.TextButton(t("nav_pricing"), style=ft.ButtonStyle(color=ft.Colors.WHITE)),
                ], spacing=5),
                ft.Row([
                    ft.ElevatedButton(
                        t("nav_login"),
                        on_click=lambda _: self.page.go("/login"),
                        style=ft.ButtonStyle(bgcolor="#1affffff", color=ft.Colors.WHITE),
                    ),
                    ft.ElevatedButton(
                        t("nav_free_trial"),
                        icon=ft.icons.ROCKET_LAUNCH,
                        on_click=lambda _: self.page.go("/register"),
                        style=ft.ButtonStyle(bgcolor=ft.Colors.CYAN_600, color=ft.Colors.WHITE),
                    ),
                ], spacing=10),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            padding=20,
            bgcolor="#0dffffff",
            blur=10,
        )

    def build_stat(self, number, label):
        return ft.Container(
            content=ft.Column([
                ft.Text(number, size=48, weight=ft.FontWeight.BOLD, color=ft.Colors.CYAN_400),
                ft.Text(label, size=16, color=ft.Colors.GREY_400, text_align=ft.TextAlign.CENTER),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=5),
            padding=30,
        )

    def build(self):
        return ft.View(
            "/",
            controls=[
                ft.Column([
                    self.build_navbar(),
                    # Hero
                    ft.Container(
                        content=ft.Column([
                            ft.Container(height=40),
                            ft.Container(
                                content=ft.Row([
                                    ft.Icon(ft.icons.TRENDING_UP, size=16, color=ft.Colors.CYAN_400),
                                    ft.Text(t("hero_badge"), size=14, weight=ft.FontWeight.BOLD, color=ft.Colors.CYAN_400),
                                ], spacing=8, alignment=ft.MainAxisAlignment.CENTER),
                                bgcolor="#1a00ffff",
                                border=ft.border.all(1, ft.Colors.CYAN_600),
                                border_radius=20,
                                padding=ft.padding.symmetric(horizontal=20, vertical=8),
                            ),
                            ft.Container(height=30),
                            ft.Text(t("hero_title_1"), size=56, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE, text_align=ft.TextAlign.CENTER),
                            ft.Text(t("hero_title_2"), size=56, weight=ft.FontWeight.BOLD, color=ft.Colors.CYAN_400, text_align=ft.TextAlign.CENTER),
                            ft.Container(height=20),
                            ft.Container(
                                content=ft.Text(t("hero_subtitle"), size=20, color=ft.Colors.GREY_400, text_align=ft.TextAlign.CENTER),
                                width=800,
                            ),
                            ft.Container(height=40),
                            ft.Row([
                                ft.ElevatedButton(
                                    t("hero_cta_start"),
                                    icon=ft.icons.ROCKET_LAUNCH,
                                    on_click=lambda _: self.page.go("/register"),
                                    style=ft.ButtonStyle(bgcolor=ft.Colors.CYAN_600, color=ft.Colors.WHITE, padding=ft.padding.symmetric(horizontal=30, vertical=20)),
                                    height=65,
                                ),
                                ft.OutlinedButton(
                                    t("hero_cta_demo"),
                                    icon=ft.icons.DASHBOARD,
                                    on_click=lambda _: self.page.go("/dashboard"),
                                    style=ft.ButtonStyle(color=ft.Colors.WHITE, side=ft.BorderSide(2, ft.Colors.WHITE), padding=ft.padding.symmetric(horizontal=30, vertical=20)),
                                    height=65,
                                ),
                            ], alignment=ft.MainAxisAlignment.CENTER, spacing=20),
                            ft.Container(height=20),
                            ft.Row([
                                ft.Icon(ft.icons.CHECK_CIRCLE, size=20, color=ft.Colors.GREEN_400),
                                ft.Text(t("hero_social_proof"), size=14, color=ft.Colors.GREY_500),
                                ft.Text("•", color=ft.Colors.GREY_700),
                                ft.Text(t("hero_no_card"), size=14, color=ft.Colors.GREY_500),
                            ], alignment=ft.MainAxisAlignment.CENTER, spacing=8),
                            ft.Container(height=60),
                        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                        padding=40,
                    ),
                    # Stats
                    ft.Container(
                        content=ft.Row([
                            self.build_stat("1,000+", t("stats_campaigns")),
                            self.build_stat("50K+", t("stats_emails")),
                            self.build_stat("99.9%", t("stats_uptime")),
                            self.build_stat("24/7", t("stats_support")),
                        ], alignment=ft.MainAxisAlignment.CENTER, spacing=40, wrap=True),
                        padding=60,
                        bgcolor="#08ffffff",
                    ),
                    # CTA
                    ft.Container(
                        content=ft.Column([
                            ft.Text(t("cta_ready"), size=40, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE, text_align=ft.TextAlign.CENTER),
                            ft.Container(height=20),
                            ft.Text(t("cta_join"), size=18, color=ft.Colors.GREY_400, text_align=ft.TextAlign.CENTER),
                            ft.Container(height=40),
                            ft.ElevatedButton(
                                t("cta_button"),
                                icon=ft.icons.ROCKET_LAUNCH,
                                style=ft.ButtonStyle(bgcolor=ft.Colors.CYAN_600, color=ft.Colors.WHITE, padding=ft.padding.symmetric(horizontal=40, vertical=25)),
                                height=70,
                                on_click=lambda _: self.page.go("/register"),
                            ),
                        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                        padding=80,
                        bgcolor="#1a00ffff",
                    ),
                    # Footer
                    ft.Container(
                        content=ft.Column([
                            ft.Divider(color="#1affffff"),
                            ft.Container(height=20),
                            ft.Row([
                                ft.Text(t("footer_rights"), size=14, color=ft.Colors.GREY_600),
                                ft.Container(expand=True),
                                ft.TextButton(t("footer_terms"), style=ft.ButtonStyle(color=ft.Colors.GREY_500)),
                                ft.TextButton(t("footer_privacy"), style=ft.ButtonStyle(color=ft.Colors.GREY_500)),
                                ft.TextButton(t("footer_contact"), style=ft.ButtonStyle(color=ft.Colors.GREY_500)),
                            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                        ]),
                        padding=40,
                    ),
                ], spacing=0, scroll=ft.ScrollMode.AUTO),
            ],
            bgcolor="#0A0A0A",
            padding=0,
        )
