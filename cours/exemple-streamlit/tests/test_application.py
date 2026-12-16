import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


ROOT = Path(__file__).resolve().parents[1]


class StationMeteoTest(unittest.TestCase):
    def test_chaque_etape_demarre(self):
        for numero in range(1, 7):
            with self.subTest(etape=numero):
                app = AppTest.from_file(
                    str(ROOT / f"etape_{numero:02}.py"), default_timeout=30
                ).run()
                self.assertEqual(len(app.exception), 0)
                self.assertEqual(app.title[0].value, "Station météo")

    def test_filtres_et_cas_sans_resultat(self):
        app = AppTest.from_file(str(ROOT / "etape_06.py"), default_timeout=30).run()
        self.assertEqual(app.metric[0].value, "4")
        self.assertEqual(app.metric[1].value, "21.5 °C")
        self.assertEqual(len(app.dataframe[0].value), 4)

        app.selectbox[0].select("Lille").run()
        self.assertEqual(app.metric[0].value, "1")
        self.assertEqual(app.metric[1].value, "20.0 °C")
        self.assertEqual(len(app.dataframe[0].value), 1)
        self.assertEqual(
            app.info[0].value,
            "Au moins deux relevés sont nécessaires pour tracer une courbe.",
        )

        app.slider[0].set_value(30).run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(app.metric[0].value, "0")
        self.assertEqual(app.metric[1].value, "—")
        self.assertEqual(len(app.dataframe[0].value), 0)
        self.assertEqual(app.info[0].value, "Aucun relevé ne correspond à ce filtre.")


if __name__ == "__main__":
    unittest.main()
