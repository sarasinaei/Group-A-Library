#============================================================imports 
from rich.console import Console
from rich.prompt import Prompt
from rich.rule import Rule
import sys
from Modules import ui  # for access to ui.print, ui.pause 
from Modules.ui import(clear_screen, print_page_header ,show_success, show_error,
               show_warning, show_info,print_menu ,print_banner , BANNER ,login_system)
from Modules.models import Library
from Modules.charts import plot_top_borrowed_items
from Modules.storage import load_items, load_members, load_loans
from Modules.controller import LibraryController


#============================================================variables
items = load_items()
members = load_members()
loans = load_loans()
library = Library(items, members, loans)
controller = LibraryController(library)
console = Console()

#=============================================================================================== 
#                                            Main 
#===============================================================================================      
def main():
   
    if not login_system():
        return
    while True:
        clear_screen()
        print_page_header("Library Management System - Dashboard")
        print_banner()
        print_menu()
        
        choice = None
        try:
            choice = int(Prompt.ask("[cyan]\nSelect an option (1-9)[/cyan]"))
            
            match choice:
                case 1:
                    controller.handle_add_item()

                case 2:
                    controller.handle_register_member()
                    
                case 3:
                    controller.handle_show_items()

                case 4:
                    controller.handle_search_items()
   
                case 5:
                    controller.handle_borrow_item()

                case 6:
                    controller.handle_return_item()

                case 7:
                    controller.handle_overdue_report()

                case 8:
                    plot_top_borrowed_items(library)

                case 9:
                    ui.clear_screen()
                    ui.print_page_header("Goodbye!")
                    show_success("Exiting Library Management System. Goodbye!\n")
                    input("Press Enter to exit...")
                    break

                case _:
                    show_error("Invalid option!")
                    input("\nPress Enter to continue...")
                    
        except ValueError:
            show_error("Please enter a valid number!")
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:       # Ctrl+C
        console.print("\n[yellow]Interrupted. Goodbye![/yellow]")
    finally:
        if getattr(sys, "frozen", False):   # Keep console open in .exe version

            ui.pause()

