import unittest
from xml.etree import ElementTree as ET
from hello_world import app
from hello_world.formater import SUPPORTED


class FlaskrTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        self.app = app.test_client()

    def test_outputs(self):
        rv = self.app.get('/outputs')
        s = str(rv.data)
        ','.join(SUPPORTED) in s

    def test_msg_with_output(self):
        rv = self.app.get('/?output=json')
        self.assertEqual(b'{ "imie":"Alan", "msg":"Hello World!"}', rv.data)

    def test_xml(self):
        response = self.app.get('/?output=xml')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.mimetype, 'application/xml')
        root = ET.fromstring(response.data)
        self.assertEqual(root.tag, 'greetings')
        self.assertEqual(root.findtext('name'), 'Alan')
        self.assertEqual(root.findtext('msg'), 'Hello World!')
