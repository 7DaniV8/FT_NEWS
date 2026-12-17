# 18/12/2026 · 📰 Todas las noticias en una lectura (pedido de Rubén: «FT_NEWS completo»)

Nuevo `GET /news/noticias` (mismo secreto `X-FT-News-Secret`):
- Todas las noticias (eventos de la memoria) en orden de id, **incremental**: `desde_id` = el último id que ya tienes;
  `siguiente_desde_id` y `hay_mas` para paginar (hasta 1000 por llamada).
- Por noticia: `entro_en` (fecha y hora en que entró), `fecha_evento`, `fecha_publicacion`, el jugador (con `player_id`
  de FullTennis), `jugadores_involucrados` (todos los del mismo artículo), categoría, dirección, naturaleza, nivel,
  origen (EXTERNO publicada / INTERNO calculada), estado, `texto_simple`, `resumen`, `relevancia_deportiva`,
  `fragmento_original` y el artículo (título, idioma, fragmento, url, dominio).
- Filtros: `desde`, `hasta` (fecha), `jugador_id`, `internas=0` (solo las publicadas).

RankingFTR lo entrega en `/api/v1/noticias` (sin `jugador`) sin url, dominio ni fuente.

Prueba: `tests/test_noticias_todas.py`. (`test_v5_alertas.py::test_endpoints_alertas_diagnostico_buscador` ya fallaba antes
de este cambio.)
