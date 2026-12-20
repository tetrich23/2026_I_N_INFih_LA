from flask import Response, request

from hello_world import app
from hello_world.formater import JSON, PLAIN, SUPPORTED, XML, get_formatted

moje_imie = "Alan"
msg = "Hello World!"


@app.route('/')
def index():
    output = (request.args.get('output') or PLAIN).lower()
    name = request.args.get('name') or moje_imie
    if output == XML and any(
        ord(char) < 32 and char not in '\t\n\r' or char in '\ufffe\uffff'
        for char in name
    ):
        return Response('Invalid XML character', status=400,
                        mimetype='text/plain')

    body = get_formatted(msg, name, output)
    types = {JSON: 'application/json', XML: 'application/xml'}
    return Response(body, mimetype=types.get(output, 'text/plain'))


@app.route('/outputs')
def supported_output():
    return ", ".join(SUPPORTED)
