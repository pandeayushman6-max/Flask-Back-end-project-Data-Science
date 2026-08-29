import os,json
class Database:
    def __init__(self):
        pass
    def insert(self,username,email,password):
        if os.path.exists('Flask/users.json') and os.path.getsize('Flask/users.json') > 0:
            with open('Flask/users.json', 'r') as f:
                try:
                    users_data = json.load(f)
                except json.JSONDecodeError:
                    users_data = {}  # Fallback if the file is corrupted
        else:
            users_data = {}
        if(email in users_data):
            return 0

        users_data[email]=[username,password];        
        with open('Flask/users.json','w') as f:
            json.dump(users_data,f);
        return 1

    def login(self,username,email,password):
        users_data={}
        if(os.path.exists('Flask/users.json') and os.path.getsize('Flask/users.json')>0):
            with open('Flask/users.json','r') as f:
                try:
                    users_data=json.load(f)
                except json.JSONDecodeError:
                    return "File is corrupted" 
            if email in users_data:
                if(users_data[email] == [username,password]):
                    return 1;
                return 2
            return 3
        return 4

    