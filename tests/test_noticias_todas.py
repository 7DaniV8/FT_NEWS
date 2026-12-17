"""18/12/2026 (Rubén: «FT_NEWS completo: todas las noticias, con fecha, hora, jugadores involucrados y contenido completo»)."""
from fastapi.testclient import TestClient

from ft_news.app import app
from tests.test_v5_alertas import _art, _cfg, _ciclo, _gem, _lesion, _tav


def test_noticias_todas(conn, cfg, monkeypatch):
    from ft_news import config
    c = _cfg(cfg)
    gem, _ = _gem({"Juan Perez": _lesion("Juan Perez")})
    tav, _ = _tav({"Juan Perez": [_art("https://tennistourtalk.com/perez-wrist", "Perez wrist", "Juan Perez felt pain")]})
    _ciclo(conn, c, tav, gem)
    monkeypatch.setattr(config, "NEWS_SECRET", "secreto-pruebas")
    monkeypatch.setattr("ft_news.config.DB_PATH", __import__("pathlib").Path(conn.execute("PRAGMA database_list").fetchone()[2]))
    h = {"X-FT-News-Secret": "secreto-pruebas"}
    with TestClient(app) as cl:
        assert cl.get("/news/noticias").status_code == 401
        r = cl.get("/news/noticias", headers=h).json()
        ns = r["noticias"]
        assert ns, r
        ext = [n for n in ns if n["origen"] == "EXTERNO"]
        assert ext, ns
        n = ext[0]
        assert n["jugador"]["nombre"] == "Juan Perez" and n["entro_en"] and n["categoria"] and n["texto_simple"]
        assert n["articulo"]["titulo"] == "Perez wrist" and n["jugadores_involucrados"][0]["nombre"] == "Juan Perez"
        # incremental por id
        r2 = cl.get("/news/noticias", headers=h, params={"desde_id": r["siguiente_desde_id"]}).json()
        assert r2["noticias"] == [] and r2["hay_mas"] is False
        # solo publicadas
        solo = cl.get("/news/noticias", headers=h, params={"internas": 0}).json()["noticias"]
        assert all(x["origen"] == "EXTERNO" for x in solo)
