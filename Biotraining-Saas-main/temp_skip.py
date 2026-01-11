import flet as ft
from config.database import init_db
from views.auth import AuthView

# Import legacy demo components (to be refactored later, but reused for now)
# We will reuse the 'build_landing' and 'build_dashboard' from demo_completa
# by importing them or extracting them. 
# For this MVP, we will import them from demo_completa but patch the navigation.
from demo_completa import main as demo_main, AppState, t

# Initialize Database
init_db()

def main(page: ft.Page):
    # App Configuration
    page.title = "BioTraining SaaS - Enterprise"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0
    page.bgcolor = "#0A0A0A"

    # State
    auth_view = AuthView(page)
    
    # We need to reuse the demo logic for Landing/Dashboard but override routing
    # This is a temporary bridge to avoid rewriting 400 lines of UI immediately
    # In a full refactor, we would move Landing/Dashboard to their own view files.
    
    # Let's instantiate the demo main to get its helper functions if needed, 
    # but we will mostly control routing here.
    
    def logout(e):
        page.client_storage.remove("user_id")
        page.go("/")

    def route_change(route):
        page.views.clear()
        
        # Check Session
        user_id = page.client_storage.get("user_id")
        
        if page.route == "/":
            # Reuse Landing from Demo (Copying logic to avoid circular deps or complex patching)
            # ideally we should extract it. For now, we will use a modified version 
            # or redirect to the auth views.
            
            # Since extracting is cleaner, let's use the Auth View as the start 
            # if we want to show off the system, or the Landing.
            # Let's use the Landing from demo_completa by hacking it slightly?
            # No, let's just make the Auth flows work first as requested.
            
            # For simplicity in this step, I will manually reconstruct the route logic
            # combining our new Auth views with the existing Demo views.
            
            # We will use the 'demo_main' but catch the route change? 
            # No, 'demo_main' sets its own route change.
            pass

        if page.route == "/login":
            page.views.append(auth_view.build_login_view())
        elif page.route == "/register":
            page.views.append(auth_view.build_register_view())
        elif page.route == "/dashboard":
            if not user_id:
                page.go("/login")
                return
            # If logged in, show Dashboard
            # We need to import the dashboard builder. 
            # FOR NOW: We will use a wrapper that calls the underlying demo dashboard
            # But we need to make sure 'demo_completa' doesn't hijack the page.
            pass
        
        page.update()

    # --- HYBRID ROUTER STRATEGY ---
    # Because we want to keep the "Visuals" of `demo_completa.py` but use our "Logic" of `app.py`
    # We will basically COPY the UI builder functions to a new file or use them here.
    # To save time and risk, I will implement the router here and dynamically load 
    # the legacy views by importing their builder functions if possible.
    # checking demo_completa.py: it has `build_landing` and `build_dashboard` inside `main`.
    # They are not global. This makes them hard to import.
    
    # DECISION: I will copy the UI logic from demo_completa.py into `views/landing.py` and `views/dashboard.py`
    # in the next steps to ensure clean separation. 
    # For now, I'll put a placeholder here that implies this structure.
    
    # RE-STRATEGY:
    # 1. I will overwrite app.py to be the MASTER controller.
    # 2. It will import views that I'm about to extract.
    
    # Since I haven't extracted Landing/Dashboard yet, I will postpone writing the FINAL app.py 
    # until I have extracted those views. 
    # Instead, I will write `views/landing.py` and `views/dashboard.py` NOW.
    pass 

# I will return empty to not write a broken app.py yet.
# I need to extract the views first.
