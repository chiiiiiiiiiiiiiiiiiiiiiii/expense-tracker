from flask import Blueprint,request,jsonify
from expense.expense import allexpense,addu_expense,expenseupdate,deleteexpense

expense_bp =Blueprint("expense_bp",__name__) 

@expense_bp.get("/userExpenses")
def userexpenses():
    data = request.get_json()
    user = data.get("iduser")
    if not user:
        return jsonify({"error":"User id needed"}),404
    
    expenses = allexpense(user)
    return jsonify(expenses)

@expense_bp.post("/addexpense")
def add_expense():
    data =request.get_json()
    id = data.get("iduser")
    title = data.get("title")
    category = data.get("category")
    amount = data.get("amount")
    if not id:
        return jsonify({"error":"User id needed"}),404
    
    expense = addu_expense(id,title,category,amount,detail = data.get("details"),goal = data.get("goal"))
    return jsonify(expense)

@expense_bp.put("/uexpense")
def updateexpense():
    data = request.get_json()
    ide = data.get("id")
    id = data.get("iduser")
    title = data.get("title")
    category = data.get("category")
    amount = data.get("amount")
    if not id:
        return jsonify({"error":"User id needed"}),404
    
    expense = expenseupdate(ide,id,title,category,amount,detail = data.get("details"),goal = data.get("goal"))
    return jsonify(expense)

@expense_bp.delete("/dexpense")
def re_expense():
    data = request.get_json()
    id = data.get("id")
    iduser = data.get("iduser")
    if not id:
        return jsonify({"error":"User id needed"}),404
    
    expense = deleteexpense(id,iduser)
    return jsonify(expense)