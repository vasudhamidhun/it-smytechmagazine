from flask import Flask,render_templates,request
app=Flask(__name__)
@app.route('/',methods=["GET","POST"])
def register():
    if request.method=="POST":
        username=request.form['username']
        password=request.form['password']
        return f"user {username} registered successfully"
    return render_templates('register.html')
if __name__=='__main__':
    app.run(debuf=True)