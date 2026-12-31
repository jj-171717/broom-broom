import unittest
from validate import check_source, check_header, check_look


class ValidationTests(unittest.TestCase):
    def test_short_function(self):
        check_source("void Show()\n{\n    Render();\n}\n", "cs")

    def test_excess_lines(self):
        source = "void Show()\n{\n" + "    Render();\n" * 15 + "}\n"
        with self.assertRaises(ValueError):
            check_source(source, "cs")

    def test_compacted_statements(self):
        with self.assertRaises(ValueError):
            check_source("void Show()\n{\n    Stop(); Start();\n}", "cs")

    def test_python_limit(self):
        with self.assertRaises(ValueError):
            check_source("def show():\n" + "    render()\n" * 15, "py")

    def test_stacked_python(self):
        with self.assertRaises(ValueError):
            check_source("def show():\n    a();b()", "py")

    def test_url_before_stacked_statement(self):
        with self.assertRaises(ValueError):
            check_source('void Show()\n{\n    Log("https://x"); Go();\n}', "cs")

    def test_long_multiline_signature(self):
        source = "void Show(int first,\n    int last)\n{\n" + "    Render();\n" * 14 + "}"
        with self.assertRaises(ValueError):
            check_source(source, "cs")

    def test_missing_description(self):
        with self.assertRaises(ValueError):
            check_header("---\nname: mobile-racing-art\n---\n")


class LookGateTests(unittest.TestCase):
    BRIEF = "# Car\n\n## Must read at phone size\n\n- [ ] one\n- [ ] two\n- [ ] three\n"

    def test_vehicle_brief_names_what_must_be_seen(self):
        check_look(self.BRIEF)
        for broken in ("# Car\n", self.BRIEF.replace("- [ ] three\n", ""),
                       "# Car\n- [ ] one\n- [ ] two\n- [ ] three\n",
                       self.BRIEF + "- [ ] more\n" * 4,
                       self.BRIEF.replace("- [ ] one", "<!--\n- [ ] one") + "-->\n",
                       self.BRIEF.replace("- [ ] three\n", "\n# Other\n- [ ] three\n")):
            with self.assertRaises(ValueError):
                check_look(broken)


if __name__ == "__main__":
    unittest.main()
