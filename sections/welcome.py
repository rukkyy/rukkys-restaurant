from nicegui import ui

#holder URL for the Welcome section image
WELCOME_IMAGE = ('assets/home2.jpg')



#ui.image("assets/home2.jpg").classes("w-64 h-64 ")

def render():

 with ui.column().classes('w-full flex-col items-center py-16 px-4 md:flex-row md:space-x-8 md:px-12'):
        # Left side - text content
        with ui.column().classes('w-full md:w-1/2 items-center md:items-start text-center md:text-left '):
            ui.label('RUKKS HAVEN').classes('text-2xl font-light text-blue mt-2')
            ui.label('WELCOME').classes('text-6xl font-bold')
            ui.label('''Rukk’s Haven is your trusted space for comfort, style, and convenience.
We provide more than just accommodation — we create experiences. From cozy short stays and modern apartments to long-term rentals, every space is carefully curated to suit your lifestyle and needs. At Rukk’s Haven, we believe your stay should feel like home, no matter where you are.''').classes('mt-4 text-l text-gray-700 leading-relaxed')
            #ui.link('OUR STORY', '#').classes('mt-6 text-blue font-semibold border-b border-blue pb-1')

        # Right side - image
        with ui.column().classes('w-1/2 h-1/2 md:w-1/2 mt-8 md:mt-0'):
            ui.image(WELCOME_IMAGE).classes('rounded-lg shadow-lg object-cover h-[480px]')