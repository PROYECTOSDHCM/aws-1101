import flet as ft
from config.database import init_db
from views.auth import AuthView
from views.landing import LandingView
from views.dashboard import DashboardView

# Initialize Database tables
init_db()

def main(page: ft.Page):
    # App Configuration
    page.title = "BioTraining SaaS - Enterprise Platform"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0
    page.bgcolor = "#0A0A0A"

    # View Instances
    auth_view = AuthView(page)
    landing_view = LandingView(page)
    dashboard_view = DashboardView(page)

    def route_change(route):
        page.views.clear()
        
        # Check Session state
        user_id = page.client_storage.get("user_id")
        
        print(f"DEBUG: Route: {page.route}, User ID: {user_id}") # Debug log

        if page.route == "/" or page.route == "":
            page.views.append(landing_view.build())
            
        elif page.route == "/login":
            if user_id:
                page.go("/dashboard")
                return
            page.views.append(auth_view.build_login_view())
            
        elif page.route == "/register":
            if user_id:
                page.go("/dashboard")
                return
            page.views.append(auth_view.build_register_view())
            
        elif page.route == "/dashboard":
            if not user_id:
                # Redirect to login if trying to access dashboard without session
                page.go("/login")
                return
            page.views.append(dashboard_view.build())
        
        page.update()

    def view_pop(view):
        page.views.pop()
        top_view = page.views[-1]
        page.go(top_view.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop

    # Handle initial route
    page.go(page.route)

if __name__ == "__main__":
    # Web view for SaaS experience
    ft.app(
        target=main, 
        view=ft.AppView.WEB_BROWSER, 
        port=8000
    )
