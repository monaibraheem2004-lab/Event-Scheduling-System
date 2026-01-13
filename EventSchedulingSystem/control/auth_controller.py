class AuthController:
    def authenticate_user(self, username, password):
        # Simple authentication logic
        if username == "admin" and password == "1234":
            return True
        return False
