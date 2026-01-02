from flask import Flask, render_template, request, redirect
import uuid
from CodeBin_Database import add_entry, get_data, delete_entry
from datetime import datetime

app = Flask(__name__)

def generate_uid():
    uid = uuid.uuid4()
    new_uid = str(uid)[:4]
    return new_uid



@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        title = request.form.get("title")
        content = request.form.get("content")
        language = request.form.get("language")
        expiry = request.form.get("expiry")
        is_password_protected = request.form.get("is_password_protected")
        password = request.form.get("password")
        burn_after_read = request.form.get("burn_after_read")

        uid = generate_uid()

   
        if not is_password_protected:
            is_password_protected = "off"
        if not burn_after_read:
            burn_after_read = "off"

        current_time = datetime.now().timestamp()

        expiry_mapping = {
            "never": 0,
            "1m": current_time + 60,
            "3h": current_time + 3 * 3600,
            "24h": current_time + 24 * 3600,
            "1w": current_time + 7 * 86400,
            "1M": current_time + 30 * 86400
        }

      
        expiry = expiry_mapping.get(expiry.lower(), 0)

        add_entry(uid, title, content, expiry, is_password_protected, password, language, burn_after_read)

        return redirect(f"/{uid}")

    return render_template("home.html")



@app.route('/<uid>')
def view_paste(uid):
    paste_data = get_data(uid)

    if not paste_data:
        return render_template("404.html")

    paste_id, title, content, expiry, is_password, password, language, burn_after_read = paste_data[0]
    current_time = datetime.now().timestamp()

    if expiry != 0 and current_time > expiry:
        delete_entry(paste_id)
        return render_template("404.html")


    if is_password == 'on':
        return render_template("password.html", paste_id=uid)

    if burn_after_read == 'on':
        rendered_html = render_template("view_page.html",
                                        paste_id=uid,
                                        title=title,
                                        content=content)
        delete_entry(paste_id)
        return rendered_html


    return render_template("view_page.html",
                           paste_id=uid,
                           title=title,
                           content=content)



@app.route('/verify_password/<paste_id>', methods=["POST"])
def verify_password(paste_id):
    entered_password = request.form.get('password')
    data = get_data(paste_id)

    if not data:
        return render_template('404.html')

    paste = data[0]
    correct_password = paste[5]

    if entered_password == correct_password:
        return render_template('view_page.html',
                               paste_id=paste_id,
                               title=paste[1],
                               content=paste[2])
    else:
        return render_template('password.html',
                               paste_id=paste_id,
                               error="Incorrect password")


@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")


if __name__ == "__main__":
    app.run()

