from nicegui import ui


ui.add_head_html('<link rel="stylesheet" href="/assets/reset.css"/>')


def render():
    # big container
    with ui.element("div").classes(
        "bg-cover bg-center w-screen h-screen flex flex-col"
    ).style(
        "background-image:url(/assets/home1.jpg);"
    ):
    
        # Navbar: 3 sections in a flex row
        with ui.element("nav").classes(
            "flex flex-row items-center w-full px-20 py-10 fixed left-0 top-0 z-10"
        ):
            # Left: Logo
            ui.label("LOGO").classes("text-white text-2xl font-bold flex-1 text-left")

            # Center: Nav links
            with ui.element("div").classes("flex flex-row flex-1 justify-center items-center space-x-6"):
                navlinks = [
                    {"title": "Home", "path": "/"},
                    {"title": "Menu", "path": "/"},
                    {"title": "Gallery", "path": "/gallery"},
                    {"title": "About", "path": "/"},
                    {"title": "Blog", "path": "/"},
                    {"title": "Contact", "path": "/"}
                ]
                for item in navlinks:
                    ui.link(item["title"], item["path"]).classes("text-white hover:text-yellow-400 font-medium")

            # Right: Socials
            with ui.row().classes("flex-1 justify-end space-x-4"):
                ui.html('<i class="fa-brands fa-facebook-f"></i>').classes("text-white text-xl ")
                ui.html('<i class="fa-brands fa-instagram"></i>').classes("text-white text-xl ")
                ui.html('<i class="fa-brands fa-twitter"></i>').classes("text-white text-xl ")
            

        # Hero content (centered)
        with ui.element("div").classes(
            "text-white font-bold text-center bg-black/70 h-full w-full flex flex-col items-center justify-center"
        ):
            ui.label("Welcome to").classes("text-wite-500 font-sans text-4xl font-bold mb-6")
            ui.label("Rukk's Haven").classes("text-white text-6xl font-extrabold mb-10")
            ui.button("Explore here").classes("bg-yellow-500 text-white font-semibold px-7 py-5 rounded-full shadow-lg")





