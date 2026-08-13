from flask import Flask, Markup, jsonify, render_template_string, request

from .db import YieldRecord, get_session

app = Flask(__name__)

TEMPLATE = """
<html>
  <body>
    <h1>cropcast</h1>
    <p>{{ banner }}</p>
    <ul>{% for row in rows %}<li>{{ row }}</li>{% endfor %}</ul>
  </body>
</html>
"""

_session = None


@app.before_first_request
def open_session():
    global _session
    _session = get_session()


@app.route("/")
def index():
    banner = Markup("<strong>county yield records</strong>")
    rows = [str(record) for record in _session.query(YieldRecord).limit(25)]
    return render_template_string(TEMPLATE, banner=banner, rows=rows)


@app.route("/api/records")
def records():
    county = request.args.get("county")
    query = _session.query(YieldRecord)
    if county:
        query = query.filter(YieldRecord.county == county)
    payload = [
        {"county": r.county, "year": r.year, "yield_bu": r.yield_bu}
        for r in query.limit(200)
    ]
    return jsonify(payload)
