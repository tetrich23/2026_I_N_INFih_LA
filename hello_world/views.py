from hello_world import app
from hello_world.formater import get_formatted
from hello_world.formater import SUPPORTED, PLAIN, XML
from flask import Response, request

moje_imie = "Alan"
msg = "Hello World!"


@app.route('/')
def index():
    output = (request.args.get("output") or PLAIN).lower()
    body = get_formatted(msg, moje_imie, output)
    if output == XML:
        return Response(body, mimetype="application/xml")
    return body


@app.route('/outputs')
def supported_output():
    return ", ".join(SUPPORTED)
