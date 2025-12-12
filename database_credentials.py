class DatabaseCredentials:
    __host__="localhost",
    __user__="root",
    __password__="root"
    def get_credentials(self):
        return {
            "host": self.__host__,
            "user": self.__user__,
            "password": self.__password__
        }
    