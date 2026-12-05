from .models import Book, Magazine , Member
from .ui import (clear_screen, print_page_header, show_error, show_success, show_warning, show_info, ask_continue, Prompt, console ,
build_items_table ,build_overdue_table)
from .storage import save_items , save_members ,save_loans
from rich.table import Table
from rich.rule import Rule
from rich import box
from rich.panel import Panel

class LibraryController:
    def __init__(self, library):
        self.library = library
    
    def handle_add_item(self):
        while True:
            clear_screen()
            print_page_header("ADD NEW ITEM")
            try:
                user_choice = Prompt.ask("\n\n[bold cyan]Choose Item type[/bold cyan] (1: Book / 2: Magazine, or 'Q' to return)").strip()

                # Return to the main menu
                if user_choice.upper() == "Q":
                    return

                if user_choice != "1" and user_choice != "2":
                    show_error("Please enter 1 or 2!")

                    if not ask_continue():
                        return
                else:
                    item_type = int(user_choice)

                    # Set the correct prefix for the selected item type
                    if item_type == 1:
                        prefix = "B"
                        i_type ="book"
                    else:
                        prefix = "M"
                        i_type ="magazine"

                    # Ask for an ID until a unique one is entered
                    item_id = ""

                    while item_id == "":
                        
                        clear_screen()
                        print_page_header("ADD NEW ITEM")
                        show_info(f"\n\nPlease enter {i_type} details:[dim white](Press 'Q' at any time to return to menu)[/dim white]")                                                                       
                        raw_id = input(f"\nItem ID (e.g. {prefix}1001 or only digits): ").strip().upper()
                        if raw_id == "Q" :
                            return

                        
                        # Check if empty first to prevent Error
                        if raw_id == "":
                            show_error("Item ID cannot be empty!")
                            input("\nPress Enter to try again...")
                        else:
                            if raw_id.isdigit():
                                checked_id = prefix + raw_id
                            else:
                                checked_id = raw_id

                            if checked_id[0] != prefix or not checked_id[1:].isdigit():
                                show_error(f"Enter a valid ID, for example {prefix}1001!")
                                input("\nPress Enter to try again...")
                            else:
                                # Check if ID already exists in the library
                                id_exists = False
                                for itm in self.library.items:
                                    if str(itm.item_id).strip().upper() == checked_id.strip().upper():
                                        id_exists = True
                                        break

                                if id_exists:
                                    show_error(f"Item ID '{checked_id}' already exists! Try another ID.")
                                    input("\nPress Enter to try again...")
                                else:
                                    item_id = checked_id
                    item_title = input("Title: ").strip()
                    if item_title.upper() == "Q" :
                        return
                    
                    author = input("Author: ").strip()
                    if author.upper() == "Q":
                        return
                    
                    copies_input = input("Total copies: ").strip()
                    if copies_input.upper() == "Q" :
                        return
                    
                    if copies_input.isdigit() and int(copies_input) > 0:
                        copies = int(copies_input)

                        # Create Book or Magazine instance
                        if item_type == 1:
                            isbn = input("ISBN: ").strip()
                            if isbn.upper() == "Q":
                                return
                            
                            item = Book(
                                item_id=item_id,
                                title=item_title,
                                author=author,
                                copies=copies,
                                available=copies,
                                isbn=isbn
                            )
                        else:
                            issue = input("Issue: ").strip()
                            if issue.upper() == "Q".strip().upper() :
                                return
                            item = Magazine(
                                item_id=item_id,
                                title=item_title,
                                author=author,
                                copies=copies,
                                available=copies,
                                issue=issue
                            )

                        # Add the item to library with duplicate check
                        if not self.library.add_item(item):
                            show_error(f"Item ID '{item.item_id}' already exists!")
                            input("\nPress Enter to try again...")
                            continue

                        # Save data only if successfully added
                        save_items(self.library.items)

                        show_success(
                            f"Item: '{item_title}', "
                            f"with ID: '{item.item_id}' "
                            f"successfully added"
                        )

                        if not ask_continue():
                            return
                    else:
                        show_error("Copies must be a number greater than 0!")

                        if not ask_continue():
                            return

            except ValueError:
                show_error("Please enter a valid number!")

                if not ask_continue():
                    return


    def handle_register_member(self):
        running = True
        while running:
            clear_screen()
            print_page_header("REGISTER NEW MEMBER")
            
            prefix = "P"
            member_id = ""

            # Step 1: Get valid Member ID
            while member_id == "":
                clear_screen()
                print_page_header("REGISTER NEW MEMBER")
                show_info(f"\n\n[bold]Please enter member details:[dim white](Press 'Q' at any time to return to menu)[/dim white][bold]")

                raw_id = input(f"\nEnter Member ID (e.g. {prefix}101 or only digits): ").strip().upper()

                if raw_id == "Q":
                    return

                if raw_id == "":
                    show_error("Member ID cannot be empty!")
                    input("\nPress Enter to try again...")
                else:
                    if raw_id.isdigit():
                        checked_id = prefix + raw_id
                    else:
                        checked_id = raw_id

                    if checked_id[0] != prefix or not checked_id[1:].isdigit():
                        show_error(f"Enter a valid ID, for example {prefix}101!")
                        input("\nPress Enter to try again...")
                    else:
                        id_exists = False
                        for m in self.library.members:
                            if str(m.member_id).strip().upper() == checked_id.strip().upper():
                                id_exists = True
                                break

                        if id_exists:
                            show_error(f"Member ID '{checked_id}' already exists! Try another ID.")
                            input("\nPress Enter to try again...")
                        else:
                            member_id = checked_id

            # Step 2: Get Member Name
            name = ""
            while name == "":
                name_input = input("Enter Full Name: ").strip()
                if name_input.upper() == "Q":
                    return

                if name_input == "":
                    show_error("Name cannot be empty!")
                    if not ask_continue():
                        return
                else:
                    name = name_input

            # Step 3: Register and Save
            member = Member(member_id=member_id, name=name, active_loans=[])

            if self.library.register_member(member):
                save_members(self.library.members)
                show_success(f"Member: '{name}' successfully registered with ID: {member_id}")
            else:
                show_error(f"Member ID '{member_id}' already exists!")

            if ask_continue() == False:
                running = False

    def handle_show_items(self): 
        print_page_header("SHOW LIBRARY ITEMS")
        if not self.library.items:
            show_warning("No items found in the library!")
        else:
            table = build_items_table(
                self.library.items, 
                title="\n[bold cyan] I T E M S   L I S T [/bold cyan]"
            )
            console.print(table)
        input("\nPress Enter to return to menu...")
    
    def handle_search_items(self):
        while True:
            clear_screen()
            print_page_header("SEARCH ITEM")

            show_info(f"\n\n[dim white](Press 'Q'  to return to menu)[/dim white]")  
            #search_term = input("\nEnter title or author keyword to search: ").strip().lower()
            search_term = Prompt.ask("\n[bold cyan]Enter title or author keyword to search[/bold cyan] ").strip().lower()

            # Return to the main menu
            if search_term.upper() == "Q":
                return

            if search_term  == "Q" :
                return
            
            if not search_term:
                show_error("\nError! Search term cannot be empty!")
            else:
                found_items = []
                for item in self.library.items:
                    if (search_term in item.title.lower() or 
                        search_term in item.author.lower()):
                        found_items.append(item)

                if found_items:
                    clear_screen()
                    print_page_header("SEARCH ITEMS")
                    table = build_items_table(found_items,title="\n[bold cyan] S E A R C H   R E S U L T S [/bold cyan]"
                    )
                    console.print(table)
                else:
                    show_warning("\nNo items found matching your search.")

            if not ask_continue():
                return
    

    def handle_borrow_item(self):
        while True:
            clear_screen() 
            print_page_header("BORROW ITEMS")
            #Get Item 
            show_info(f"\n\nPlease fill borrowing details:[dim white](Press 'Q' at any time to return to menu)[/dim white]") 
            item_id = Prompt.ask("\nEnter item ID [dim white](include 'B' or 'M' - e.g. B1001, M2001 )[/dim white] ").strip().upper()
            if item_id == "Q":
                return
            
            item = None
            for i in self.library.items:
                if str(i.item_id).upper() == item_id:
                    item = i
                    break

            if item is None:
                show_error(f"\nError! Item [dim white]{item_id}[/dim white]  not found.")
            else:
                #Get Member ID
                member_id = Prompt.ask("\nEnter member ID: [dim white](include 'P' - e.g. P101 )[/dim white] ").strip().upper()
                if member_id == "Q":
                    return

                member = None
                for m in self.library.members:
                    if str(m.member_id) == member_id:
                        member = m
                        break

                if member is None:
                    show_error(f"\nError! Member [dim white]{member_id}[/dim white] not found.")

                elif self.library.active_loans_count(member) >= 3:
                    show_error(f"\nBorrowing failed! Member: [dim white]{member_id}[/dim white] has reached the maximum limit of 3 active loans.")

                elif self.library.has_active_loan_for_item(member , item):
                    show_error(f"\nBorrowing failed! member: [dim white]{member_id}[/dim white] already has an active loan for item: [dim white]{item_id}[/dim white] ")   

                elif item.available <= 0:
                    show_error(f"\nBorrowing failed! No copies available for item: [bold white]{item_id}[/bold white].")

                else:
                    loan = self.library.borrow(item, member)
                    if loan is None:
                        show_error("\nBorrowing failed! loans is empty.")
                    else:    
                        save_items(self.library.items)     # save data
                        save_loans(self.library.loans)     # save data
                        save_members(self.library.members) # save data

                        show_success(f"\nItem :[bold white]{item_id}[/bold white] borrowed successfully by [bold white]{member_id}[/bold white] !")
                        show_success(f"\nBorrowed on: [dim white]{loan.borrow_date} [/dim white] | Due Date: [dim white]{loan.due_date}[/dim white]")

            if not ask_continue():
                return
   
    def handle_return_item(self):
        while True:
            clear_screen()
            print_page_header("RETURN ITEMS")

            # Get member and item IDs from user input
            show_info(f"\n\nPlease fill returning details:[dim white](Press 'Q' at any time to return to menu)[/dim white]") 
            item_id = Prompt.ask("\nEnter item ID [dim white](include 'B' or 'M' -e.g. B1001, M2001)[/dim white]").strip().upper()
            if item_id == "Q":
                return

            item = None
            for i in self.library.items:
                if str(i.item_id).upper() == item_id:
                    item = i
                    break

            if item is None:
                show_error(f"\nError! Item '{item_id}' not found.")
            else:
                member_id = Prompt.ask("\nEnter member ID [dim white](include 'P' -e.g. P101):[/dim white]").strip().upper()
                if member_id == "Q":
                    return

                member = None
                for m in self.library.members:
                    if str(m.member_id).upper() == member_id:
                        member = m
                        break

                if member is None:
                    show_error(f"\nError! Member [dim white]{member_id}[/dim white] not found.")
                else:
                    # return and calculate late fine
                    fine = self.library.return_item(item, member)
                    save_items(self.library.items)      # save data
                    save_loans(self.library.loans)      # save data
                    save_members(self.library.members)  # save data
                    if fine is None:
                        show_error("\nNo active loan found for this member and item.")
                    else:
                        show_success(f"\nItem '{item_id}' returned successfully!")
                        if fine > 0:
                            show_warning(f"\nItem '{item_id}' was overdue.Late fine to pay: $[dim red]{fine:.2f}[dim red]")
                        else:
                            show_success("Item returned on time. No fine.")

            if not ask_continue():
                return
    
    def handle_overdue_report(self):
        while True:
            clear_screen()
            user = "admin"
            console.log(f"Overdue report generated by:[cyan]{user}[/cyan]")
            console.print(Rule(f"[bold orange1]{"OVERDUE & FINE REPORTS"}[/bold orange1]", style="bold deep_sky_blue4"))
            
            active_loans = self.library.get_active_loans()  # all active loans
            overdue_loans = self.library.overdue_report()   # overdue loans

            # Check if both lists are empty
            if not active_loans and not overdue_loans:
                show_success("No active loans or overdue records found!")
                input("Press Enter to continue...")
                return

            active_table, fines_table = build_overdue_table(self.library, active_loans) 

            # Display active loans table if items exist
            if active_loans and active_table:
                console.print(active_table)
                console.print("\n")

            # Display fines/overdue table if records exist
            if overdue_loans and fines_table:
                console.print(fines_table)
                console.print("\n")
        
            if not ask_continue():
                return
