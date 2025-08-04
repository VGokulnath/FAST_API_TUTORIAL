# hashing.py

from passlib.context import CryptContext

pwd_cxt = CryptContext(schemes=["bcrypt"], deprecated="auto")

class Hash():
    @staticmethod
    def bcrypt(password: str):
        return pwd_cxt.hash(password)

    # FIX: Swap the parameter order here to be more intuitive
    @staticmethod
    def verify(plain_pswd, hashed_pswd):
        return pwd_cxt.verify(plain_pswd, hashed_pswd)