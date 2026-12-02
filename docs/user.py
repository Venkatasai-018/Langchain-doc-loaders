class UserService:

    def create_user(self, name):
        return f"User {name} created"

    def delete_user(self, user_id):
        return f"User {user_id} deleted"


class EmailService:

    def send_email(self, email):
        print(f"Sending email to {email}")