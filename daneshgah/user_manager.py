import time

class UserManager:
    def __init__(self, users_file='data/users.txt', lock_file='data/lock_status.txt'):
        self.users_file = users_file
        self.lock_file = lock_file

    def register(self, username, password):
        # TODO: ثبت‌نام کاربر جدید
        pass

    def login(self, username, password):
        # TODO: ورود کاربر و بررسی قفل بودن حساب
        pass

    def lock_account(self, username):
        # TODO: قفل کردن حساب کاربری
        pass

    def is_locked(self, username):
        # TODO: بررسی قفل بودن حساب
        return False