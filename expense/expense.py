from database.connection import get_connection


def allexpense(iduser):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary = True)
        cursor.execute("SELECT * FROM expense WHERE iduser = %s",(iduser,))
        data = cursor.fetchall()
        conn.close()
        cursor.close()
        return "Successfull sent", data
    
    except Exception as e:
        print("Error",str(e))
        return {"Allexpense:",e}

def addu_expense(iduser,title,category,amount,detail = None ,goal = None):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary = True)
        if not iduser:
            return "Retry"
        
        cursor.execute("INSERT INTO expense(iduser,title,category,amount,details,goal) VALUES( %s, %s,%s,%s,%s,%s)",(iduser,title,category,amount,detail,goal))
        conn.commit()
        conn.close()
        cursor.close()
        return "Expense has been added"

    except Exception as e:
        print("Add expense error:", str(e))
        return {"Add expense Error:",e}
    
def expenseupdate(ide,iduser,title,category,amount,detail = None ,goal = None):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        if not iduser:
            return "RETRY"
        
        cursor.execute("UPDATE expense SET title = %s ,category  = %s,amount  = %s,details  = %s,goal  = %s  WHERE id = %s AND iduser = %s",(title,category,amount,detail,goal,ide,iduser))
        cursor.fetchone()
        conn.commit()
        conn.close()
        cursor.close()
        return "Expense has been updated"
    
    except Exception as e:
        print("update expense error:", str(e))
        return {"update expense Error:",e}
    

def deleteexpense(id,iduser):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary = True)
        if not iduser:
            "Not required of you"

        cursor.execute("DELETE FROM expense WHERE id = %s AND iduser = %s",(id, iduser))
        conn.commit()
        conn.close()
        cursor.close()
        return "Deleted successfully"
    
    except Exception as e:
        print("Delete expense error:", str(e))
        return {"Delete expense Error:",e}
