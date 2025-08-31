class Password_manager:
    def __init__(self, initial_password):
        # Start with an initial password
        self.old_passwords = [initial_password]

    def get_password(self):
        """Return the current password."""
        return self.old_passwords[-1]

    def set_password(self, new_password):
        """
        Set a new password if it hasn't been used before.
        Returns True if successful, False otherwise.
        """
        if new_password not in self.old_passwords:
            self.old_passwords.append(new_password)
            return True
        return False

    def is_correct(self, password):
        """Check if the provided password matches the current password."""
        return password == self.get_password()


# Example usage
pm = Password_manager("start123")

print("Current password:", pm.get_password())     # start123
print("Set new password:", pm.set_password("hello123"))  # True
print("Set same password:", pm.set_password("start123")) # False
print("Current password:", pm.get_password())     # hello123
print("Check correct password:", pm.is_correct("hello123")) # True
print("Check wrong password:", pm.is_correct("wrongpass"))  # False
