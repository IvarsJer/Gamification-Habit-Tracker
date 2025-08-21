class UserProfile:
    def __init__(self, username="User", avatar_path="default_avatar.png", level=1, exp=0, max_exp=100):
        self.username = username
        self.avatar_path = avatar_path
        self.level = level
        self.exp = exp
        self.max_exp = max_exp

    def update_username(self, new_username):
        self.username = new_username

    def update_avatar(self, new_avatar_path):
        self.avatar_path = new_avatar_path

    def add_exp(self, amount):
        """Add experience points and handle level-up if necessary."""
        self.exp += amount
        while self.exp >= self.max_exp:
            self.exp -= self.max_exp
            self.level += 1
            self.max_exp += 50  # Increase max EXP for next level
