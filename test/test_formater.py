import json
import unittest
from xml.etree import ElementTree as ET

from hello_world.formater import (
    format_to_json, format_to_xml, get_formatted,
    plain_text, plain_text_lower_case, plain_text_upper_case,
)


class TestFormater(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(plain_text('Hello World!', 'Alan'),
                         'Alan Hello World!')

    def test_plain_uppercase(self):
        self.assertEqual(plain_text_upper_case('Cześć!', 'Ola'),
                         'OLA CZEŚĆ!')

    def test_plain_lowercase(self):
        self.assertEqual(plain_text_lower_case('CZEŚĆ!', 'OLA'),
                         'ola cześć!')

    def test_json(self):
        name = 'Łucja "Lu"'
        msg = 'Hello\nWorld!'
        self.assertEqual(json.loads(format_to_json(msg, name)),
                         {'imie': name, 'msg': msg})

    def test_xml(self):
        name = 'Łucja & Ola'
        msg = '2 < 3'
        root = ET.fromstring(format_to_xml(msg, name))
        self.assertEqual(root.tag, 'greetings')
        self.assertEqual(root.findtext('name'), name)
        self.assertEqual(root.findtext('msg'), msg)

    def test_format_selection(self):
        expected = {
            'plain': 'Ola Hi!',
            'plain_uppercase': 'OLA HI!',
            'plain_lowercase': 'ola hi!',
            'json': format_to_json('Hi!', 'Ola'),
            'xml': format_to_xml('Hi!', 'Ola'),
        }
        for output, value in expected.items():
            with self.subTest(output=output):
                self.assertEqual(get_formatted('Hi!', 'Ola', output), value)
