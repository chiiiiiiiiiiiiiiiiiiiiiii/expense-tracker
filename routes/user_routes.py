from flask import Blueprint,request,jsonify,session
from auth.user import sign_up ,sign_in

user_bp = Blueprint("user_bp",__name__)

@user_bp.post("/register")
def signup():
    data = request.get_json()
    user = data.get("username")
    pswd = data.get("password")
    if not user:
        return "Please input user"
    
    user_data = sign_up(user,pswd)
    return jsonify(user_data)

@user_bp.get("/signin")
def signin():
    data = request.get_json()
    user = data.get("username")
    pswd = data.get("password")
    if not user:
        return "Please input user"
    
    session["userid"] = request["userid"]
    user_data = sign_in(user, pswd)   
    return jsonify(user_data)