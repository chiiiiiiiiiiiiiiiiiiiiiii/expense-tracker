from database.connection import get_connection
import bcrypt

def sign_up(user, password):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary = True)
        cursor.execute("SELECT username FROM users WHERE username = %s",
                                (user,)
                                )
        user_check = cursor.fetchone()
        if  user_check:
            return "Username already exist"
        
        hash_pass = bcrypt.hashpw(password.encode("utf-8"),bcrypt.gensalt())
        cursor.execute("INSERT INTO users (username ,password) VALUES( %s,%s) ",
                       (user,hash_pass)
                       )
        conn.commit()
        cursor.close()
        conn.close()
        return "Successfully signed up"
        
    except Exception as e:
        print("Signup error",e)
        return {"Error":str(e)}
    
def sign_in(username,password):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary = True)
        cursor.execute("SELECT * FROM users WHERE username = %s",
                       (username,)
                       )
        userdata = cursor.fetchone()

        if not userdata:
            return "Username does not exist"  
        
        hash_pswd = userdata["password"]
        userdata.pop("password",None)


        if bcrypt.checkpw(password.encode("utf-8"),hash_pswd.encode("utf-8")):
            cursor.execute("UPDATE users SET last_login = CURRENT_TIMESTAMP WHERE username = %s",(username,))
            conn.commit()
            userid = userdata["iduser"]
            username = userdata["username"]
            conn.close()
            cursor.close()
            return {"userid":userid,"username":username}
        else:
            conn.close()
            cursor.close()
            return "incorrect password or username"
        
        
    except Exception as e:
        print("Signin error", e)
        return {"Error":str(e)}
    
        