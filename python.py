class Notification:
    def __init__(self, app):
        self.app = app

    def __str__(self):
        return f"[{self.app}]"


class NotificationTray:
    def __init__(self):
        self.stack = []

    def push(self, app):
        notification = Notification(app)
        self.stack.append(notification)
        print(f" + New notification: {notification}")

    def dismiss(self):
        if self.is_empty():
            print("  No notifications to dismiss.")
            return
        dismissed = self.stack.pop()
        print(f"Dismissed: {dismissed}")

    def peek(self):
        if self.is_empty():
            print("No notifications")
            return
        print(f"Latest: {self.stack[-1]}")

    def show_all(self):
        if self.is_empty():
            print("Tray is empty.")
            return
        print(f"Notification Tray ({len(self.stack)})")
        for notification in reversed(self.stack):
            print(f"    {notification}")
        print("  " + "-" * 30)

    def is_empty(self):
        return len(self.stack) == 0


def menu():
    tray = NotificationTray()
    options = {
        "1": "Add notification",
        "2": "Dismiss latest",
        "3": "Peek at latest",
        "4": "Show all",
        "6": "Exit",
    }

    print("Notification Tray Simulator")
    print("=" * 35)

    while True:
        print("\nOptions:")
        for key, label in options.items():
            print(f"  {key}. {label}")

        choice = input("\nChoose: ").strip()

        if choice == "1":
            app = input("  App name: ").strip()
            tray.push(app)

        elif choice == "2":
            tray.dismiss()

        elif choice == "3":
            tray.peek()

        elif choice == "4":
            tray.show_all()

        elif choice == "6":
            print("\nGubie")
            break

        else:
            print("  Invalid option, try again.")


if __name__ == "__main__":
    menu()
