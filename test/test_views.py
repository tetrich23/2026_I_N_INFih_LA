import unittest
from xml.etree import ElementTree as ET
from hello_world import app


class FlaskrTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        self.app = app.test_client()

    def test_outputs(self):
        response = self.app.get('/outputs')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.text.split(', '), [
            'plain', 'plain_uppercase', 'plain_lowercase', 'json', 'xml'
        ])

    def test_default_json(self):
        response = self.app.get('/?output=json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(),
                         {'imie': 'Alan', 'msg': 'Hello World!'})

    def test_custom_json_name(self):
        response = self.app.get('/?name=apolonia&output=json')
        self.assertEqual(response.get_json(),
                         {'imie': 'apolonia', 'msg': 'Hello World!'})

    def test_name_is_per_request(self):
        self.assertEqual(self.app.get('/?name=Ola').text, 'Ola Hello World!')
        self.assertEqual(self.app.get('/').text, 'Alan Hello World!')
        self.assertEqual(self.app.get('/?name=').text, 'Alan Hello World!')

    def test_custom_xml_name(self):
        response = self.app.get('/', query_string={'name': 'Łuk & <A>',
                                                   'output': 'xml'})
        self.assertEqual(ET.fromstring(response.data).findtext('name'),
                         'Łuk & <A>')

    def test_xml_control_character(self):
        response = self.app.get('/?name=A%00B&output=xml')
        self.assertEqual(response.status_code, 400)

    def test_xml(self):
        response = self.app.get('/?output=xml')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.mimetype, 'application/xml')
        root = ET.fromstring(response.data)
        self.assertEqual(root.tag, 'greetings')
        self.assertEqual(root.findtext('name'), 'Alan')
        self.assertEqual(root.findtext('msg'), 'Hello World!')
