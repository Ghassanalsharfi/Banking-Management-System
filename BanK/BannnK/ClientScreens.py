from Screen import Screen
from User import User
from Client import Client


class ClientsScreens(Screen):
    @staticmethod
    def show(current_user):
        while True:
            Screen.draw_header("Clients Menu")

            print("Please choose an option:")

            if current_user.check_access_permission(User.PERMISSIONS["LIST_CLIENTS"]):
                print("[1] List Clients")

            if current_user.check_access_permission(User.PERMISSIONS["ADD_CLIENT"]):
                print("[2] Add New Client")

            if current_user.check_access_permission(User.PERMISSIONS["DELETE_CLIENT"]):
                print("[3] Delete Client")

            if current_user.check_access_permission(User.PERMISSIONS["UPDATE_CLIENT"]):
                print("[4] Update Client")

            if current_user.check_access_permission(User.PERMISSIONS["FIND_CLIENT"]):
                print("[5] Find Client")

            print("[0] Back to Main Menu")

            choice = input("Enter choice: ").strip()

            if choice == "1":
                # في ClientsScreens.py - في الجزء الخاص بـ List Clients (choice == "1")
               
                       if current_user.check_access_permission(User.PERMISSIONS["LIST_CLIENTS"]):
                           # الحصول على قائمة جميع العملاء
                           clients = Client.get_all_clients()
                           
                           # طباعة رأس الجدول
                           print("=" * 100)
                           print(f"{'Acc Number':<12} | {'First Name':<15} | {'Last Name':<15} | {'Email':<25} | {'Phone':<10} | {'Balance':>12}")
                           print("=" * 100)
                           
                           # طباعة بيانات كل عميل
                           for client in clients:
                               print(f"{client.AccountNumber:<12} | {client._first_name:<15} | {client._last_name:<15} | "
                                     f"{client._email:<25} | {client._phone:<10} | {client.AccountBalance:>12.2f}")
                           
                           print("=" * 100)
                           print(f"Total Clients: {len(clients)} | Total Balances: {Client.get_total_balances():.2f}")
                       else:
                           print("❌ You don't have permission to list clients.")
                   
            elif choice == "2":
                if current_user.check_access_permission(User.PERMISSIONS["ADD_CLIENT"]):
                   
                    Client.add_client_interactive()
                else:
                    print("❌ You don’t have permission to add clients.")

            elif choice == "3":
                if current_user.check_access_permission(User.PERMISSIONS["DELETE_CLIENT"]):
                    acc = input("Account Number to delete: ")
                    if Client.delete_by_account(acc):
                        print("✅ Client deleted.")
                    else:
                        print("❌ Client not found.")
                else:
                    print("❌ You don’t have permission to delete clients.")

            elif choice == "4":
                if current_user.check_access_permission(User.PERMISSIONS["UPDATE_CLIENT"]):
                    acc = input("Account Number to update: ")
                    client = Client.find(acc)
                    if client.is_empty():
                       print("❌ Client not found.")
                    else:
                         client.update_interactive()   # ✅ صح
                else:
                      print("❌ You don’t have permission to update clients.")


            elif choice == "5":
                if current_user.check_access_permission(User.PERMISSIONS["FIND_CLIENT"]):
                    acc = input("Account Number to find: ")
                    client = Client.find(acc)
                    if client.is_empty():
                        print("❌ Client not found.")
                    else:
                        print(f"{client.AccountNumber} - {client._first_name} {client._last_name} - Balance: {client.AccountBalance}")
                else:
                    print("❌ You don’t have permission to find clients.")

            elif choice == "0":
                break

            else:
                print("❌ Invalid choice.")

            input("Press Enter to continue...")
