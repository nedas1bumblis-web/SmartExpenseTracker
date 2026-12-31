import bcrypt


def hash_pwd(password:str)->str:
    pwd = bcrypt.hashpw(password.encode('utf-8'),bcrypt.gensalt(rounds=12))
    string_pwd=pwd.decode('utf-8')
    return string_pwd

def check_pwd(password:str,hashed:str)->bool:
    return bcrypt.checkpw(password.encode('utf-8'),hashed.encode('utf-8'))