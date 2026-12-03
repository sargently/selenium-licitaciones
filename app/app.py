"""Control de Licitaciones - app base para las pruebas Selenium (Tarea 4).

Login + CRUD de licitaciones de compras gubernamentales (República Dominicana):
  - RNC de 9 u 11 dígitos
  - NCF con formato B01 + 8 dígitos
  - ITBIS 18 % calculado automáticamente (redondeo half-up a 2 decimales)
  - Fecha límite no anterior a hoy
  - Estados con flujo ordenado: En evaluación -> Adjudicada -> Facturada -> Pagada (Anulada desde cualquier estado excepto Pagada)
"""
import re
import sqlite3
from datetime import date, datetime
from decimal import ROUND_HALF_UP, Decimal
from functools import wraps

from flask import Flask, flash, g, redirect, render_template, request, session, url_for

USUARIO = "admin"
CLAVE = "Admin123*"
MONTO_MAX = Decimal("999999999.99")
INSTITUCION_MAX = 50
ITBIS = Decimal("0.18")
ESTADOS = ["En evaluación", "Adjudicada", "Facturada", "Pagada", "Anulada"]
FLUJO = ["En evaluación", "Adjudicada", "Facturada", "Pagada"]
NCF_RE = re.compile(r"^B01\d{8}$")


def calcular_itbis(monto):
    m = Decimal(str(monto))
    itbis = (m * ITBIS).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return itbis, m + itbis


def transicion_valida(actual, nuevo):
    if actual == nuevo:
        return True
    if nuevo == "Anulada":
        return actual != "Pagada"
    if actual in FLUJO and nuevo in FLUJO:
        return FLUJO.index(nuevo) == FLUJO.index(actual) + 1
    return False


def create_app(db_path="licitaciones.db"):
    app = Flask(__name__)
    app.config.update(SECRET_KEY="dev-selenium", DB_PATH=db_path)

    def get_db():
        if "db" not in g:
            g.db = sqlite3.connect(app.config["DB_PATH"])
            g.db.row_factory = sqlite3.Row
        return g.db

    @app.teardown_appcontext
    def close_db(_):
        db = g.pop("db", None)
        if db:
            db.close()

    with app.app_context():
        get_db().execute(
            """CREATE TABLE IF NOT EXISTS licitaciones (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                codigo TEXT NOT NULL UNIQUE,
                institucion TEXT NOT NULL,
                rnc TEXT NOT NULL,
                ncf TEXT NOT NULL,
                monto_base REAL NOT NULL,
                fecha_limite TEXT NOT NULL,
                estado TEXT NOT NULL
            )"""
        )
        get_db().commit()

    def login_required(view):
        @wraps(view)
        def wrapped(*a, **kw):
            if not session.get("user"):
                return redirect(url_for("login"))
            return view(*a, **kw)
        return wrapped

    def validar(form, id_actual=None, estado_actual=None):
        errores = []
        codigo = form.get("codigo", "").strip()
        institucion = form.get("institucion", "").strip()
        rnc = form.get("rnc", "").strip()
        ncf = form.get("ncf", "").strip().upper()
        monto_txt = form.get("monto", "").strip()
        fecha_txt = form.get("fecha_limite", "").strip()
        estado = form.get("estado") or estado_actual or "En evaluación"

        if not codigo:
            errores.append("El código del proceso es obligatorio.")
        else:
            fila = get_db().execute("SELECT id FROM licitaciones WHERE codigo=?", (codigo,)).fetchone()
            if fila and fila["id"] != id_actual:
                errores.append("Ya existe una licitación con ese código.")
        if not institucion:
            errores.append("La institución es obligatoria.")
        elif len(institucion) > INSTITUCION_MAX:
            errores.append(f"La institución no puede exceder {INSTITUCION_MAX} caracteres.")
        if not re.fullmatch(r"\d{9}|\d{11}", rnc):
            errores.append("El RNC debe tener 9 u 11 dígitos numéricos.")
        if not NCF_RE.match(ncf):
            errores.append("El NCF debe tener el formato B01 seguido de 8 dígitos.")
        monto = None
        try:
            monto = Decimal(monto_txt)
            if not monto.is_finite():
                raise ValueError
            if monto <= 0:
                errores.append("El monto debe ser mayor que 0.")
            elif monto > MONTO_MAX:
                errores.append("El monto excede el máximo permitido.")
        except Exception:
            errores.append("El monto debe ser un número válido.")
        try:
            fecha = datetime.strptime(fecha_txt, "%Y-%m-%d").date()
            if fecha < date.today():
                errores.append("La fecha límite no puede ser anterior a hoy.")
        except ValueError:
            errores.append("La fecha límite debe tener el formato AAAA-MM-DD.")
        if estado not in ESTADOS:
            errores.append("Estado inválido.")
        elif estado_actual and not transicion_valida(estado_actual, estado):
            errores.append(f"Transición de estado no permitida: {estado_actual} → {estado}.")
        return errores, dict(codigo=codigo, institucion=institucion, rnc=rnc, ncf=ncf,
                             monto=monto, fecha_limite=fecha_txt, estado=estado)

    @app.route("/")
    def index():
        return redirect(url_for("licitaciones") if session.get("user") else url_for("login"))

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            if request.form.get("usuario") == USUARIO and request.form.get("clave") == CLAVE:
                session["user"] = USUARIO
                return redirect(url_for("licitaciones"))
            flash("Usuario o contraseña incorrectos.", "error")
        return render_template("login.html")

    @app.route("/logout")
    def logout():
        session.clear()
        return redirect(url_for("login"))

    @app.route("/licitaciones")
    @login_required
    def licitaciones():
        q = request.args.get("q", "").strip()
        db = get_db()
        if q:
            filas = db.execute(
                "SELECT * FROM licitaciones WHERE codigo LIKE ? OR institucion LIKE ? OR rnc LIKE ? ORDER BY id",
                (f"%{q}%", f"%{q}%", f"%{q}%"),
            ).fetchall()
        else:
            filas = db.execute("SELECT * FROM licitaciones ORDER BY id").fetchall()
        datos = []
        for f in filas:
            itbis, total = calcular_itbis(f["monto_base"])
            datos.append(dict(f, itbis=f"{itbis:.2f}", total=f"{total:.2f}", monto=f"{Decimal(str(f['monto_base'])):.2f}"))
        return render_template("licitaciones.html", filas=datos, q=q)

    @app.route("/licitaciones/nueva", methods=["GET", "POST"])
    @login_required
    def nueva():
        if request.method == "POST":
            errores, d = validar(request.form)
            if errores:
                for e in errores:
                    flash(e, "error")
                return render_template("form.html", titulo="Nueva licitación", f=request.form, estados=None, editando=False)
            get_db().execute(
                "INSERT INTO licitaciones (codigo, institucion, rnc, ncf, monto_base, fecha_limite, estado) VALUES (?,?,?,?,?,?,?)",
                (d["codigo"], d["institucion"], d["rnc"], d["ncf"], float(d["monto"]), d["fecha_limite"], "En evaluación"),
            )
            get_db().commit()
            flash("Licitación registrada correctamente.", "ok")
            return redirect(url_for("licitaciones"))
        return render_template("form.html", titulo="Nueva licitación", f={}, estados=None, editando=False)

    @app.route("/licitaciones/<int:fid>/editar", methods=["GET", "POST"])
    @login_required
    def editar(fid):
        fila = get_db().execute("SELECT * FROM licitaciones WHERE id=?", (fid,)).fetchone()
        if not fila:
            return redirect(url_for("licitaciones"))
        if request.method == "POST":
            errores, d = validar(request.form, id_actual=fid, estado_actual=fila["estado"])
            if errores:
                for e in errores:
                    flash(e, "error")
                return render_template("form.html", titulo="Editar licitación", f=request.form, estados=ESTADOS, editando=True)
            get_db().execute(
                "UPDATE licitaciones SET codigo=?, institucion=?, rnc=?, ncf=?, monto_base=?, fecha_limite=?, estado=? WHERE id=?",
                (d["codigo"], d["institucion"], d["rnc"], d["ncf"], float(d["monto"]), d["fecha_limite"], d["estado"], fid),
            )
            get_db().commit()
            flash("Licitación actualizada correctamente.", "ok")
            return redirect(url_for("licitaciones"))
        f = dict(codigo=fila["codigo"], institucion=fila["institucion"], rnc=fila["rnc"], ncf=fila["ncf"],
                 monto=f"{Decimal(str(fila['monto_base'])):.2f}", fecha_limite=fila["fecha_limite"], estado=fila["estado"])
        return render_template("form.html", titulo="Editar licitación", f=f, estados=ESTADOS, editando=True)

    @app.route("/licitaciones/<int:fid>/eliminar", methods=["POST"])
    @login_required
    def eliminar(fid):
        get_db().execute("DELETE FROM licitaciones WHERE id=?", (fid,))
        get_db().commit()
        flash("Licitación eliminada correctamente.", "ok")
        return redirect(url_for("licitaciones"))

    return app


if __name__ == "__main__":
    create_app().run(port=5000, debug=True)
