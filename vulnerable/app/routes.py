from flask import request, redirect, render_template, make_response, url_for, flash
from .models import get_conn
from .security import encode_session, decode_session, weak_reset_token

def register_routes(app):
    @app.route("/")
    def index():
        session = request.cookies.get("session")
        user = None
        if session:
            try:
                user = decode_session(session)
            except Exception:
                user = None
        return render_template("index.html", user=user)

    @app.route("/signup", methods=["GET", "POST"])
    def signup():
        # VULN 1: enumeração por mensagem
        if request.method == "POST":
            username = request.form.get("username", "").strip()
            email = request.form.get("email", "").strip()
            password = request.form.get("password", "")

            conn = get_conn(); cur = conn.cursor()
            cur.execute("SELECT 1 FROM users WHERE username=?", (username,))
            if cur.fetchone():
                return render_template("signup.html", error="username already exists")

            try:
                cur.execute(
                    "INSERT INTO users(username,email,password) VALUES (?,?,?)",
                    (username, email, password),
                )
                conn.commit()
                return redirect(url_for("login"))
            except Exception as e:
                return render_template("signup.html", error=str(e))
        return render_template("signup.html")

    @app.route("/login", methods=["GET", "POST"])
    def login():
        # VULN 2: 200 falha, 302 sucesso
        if request.method == "POST":
            username = request.form.get("username")
            password = request.form.get("password")
            conn = get_conn(); cur = conn.cursor()
            cur.execute(
                "SELECT id, username, email, password, is_admin FROM users WHERE username=?",
                (username,),
            )
            row = cur.fetchone()
            if not row or row[3] != password:
                return render_template("login.html", error="Invalid credentials")

            payload = {"id": row[0], "username": row[1], "admin": bool(row[4])}
            resp = make_response(redirect(url_for("dashboard")))
            resp.set_cookie("session", encode_session(payload), httponly=False, samesite="Lax")
            return resp
        return render_template("login.html")

    @app.route("/dashboard")
    def dashboard():
        session = request.cookies.get("session")
        user = None
        if session:
            try:
                user = decode_session(session)
            except Exception:
                pass
        if not user:
            return redirect(url_for("login"))
        return render_template("dashboard.html", user=user)

    @app.route("/admin")
    def admin():
        # VULN 3: confia em admin=true do cookie
        session = request.cookies.get("session")
        if not session:
            return redirect(url_for("login"))
        try:
            user = decode_session(session)
        except Exception:
            return redirect(url_for("login"))
        if not user.get("admin"):
            return "Admins only", 403
        return render_template("admin.html", user=user)

    @app.route("/reset", methods=["GET", "POST"])
    def reset():
        # VULN 4: token previsível e tickets públicos
        conn = get_conn(); cur = conn.cursor()
        if request.method == "POST":
            email = request.form.get("email")
            token = weak_reset_token(email)
            cur.execute(
                "INSERT INTO tickets(email, token, status) VALUES (?,?,?)",
                (email, token, "open"),
            )
            conn.commit()
            flash("If the email exists, a reset was issued (check tickets).")
        cur.execute("SELECT id, email, token, status FROM tickets ORDER BY id DESC")
        tickets = cur.fetchall()
        return render_template("reset.html", tickets=tickets)

    @app.route("/reset/confirm", methods=["POST"])
    def reset_confirm():
        email = request.form.get("email")
        token = request.form.get("token")
        newpass = request.form.get("newpass")
        conn = get_conn(); cur = conn.cursor()
        if token == weak_reset_token(email):
            cur.execute("UPDATE users SET password=? WHERE email=?", (newpass, email))
            conn.commit()
            return "Password reset for %s" % email
        return "Invalid token", 400
