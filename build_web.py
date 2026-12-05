# build_web.py

html_content = """<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>El peso de los que quedan</title>
    <style>
        :root {
            --beis: #E9DFD0;
            --vino: #6E1E2E;
        }
        body {
            background-color: var(--beis);
            color: var(--vino);
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            line-height: 1.6;
            margin: 0;
            padding: 0;
        }
        .container {
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
        }
        h1 {
            font-size: 2.5rem;
            line-height: 1.1;
            margin-bottom: 10px;
        }
        h2 {
            font-size: 1.5rem;
            border-bottom: 2px solid var(--vino);
            padding-bottom: 5px;
            margin-top: 40px;
        }
        .subtitle {
            font-size: 1.2rem;
            font-weight: 300;
            margin-bottom: 30px;
        }
        .card {
            background-color: #FFFFFF;
            border-radius: 12px;
            padding: 15px;
            margin: 20px 0;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        }
        .card img {
            width: 100%;
            height: auto;
            display: block;
        }
        .quote {
            font-style: italic;
            border-left: 4px solid var(--vino);
            padding-left: 15px;
            margin: 20px 0;
            font-size: 1.1rem;
        }
        .buttons {
            display: flex;
            gap: 15px;
            margin-top: 40px;
            flex-wrap: wrap;
        }
        .btn {
            background-color: var(--vino);
            color: var(--beis);
            text-decoration: none;
            padding: 12px 24px;
            border-radius: 8px;
            font-weight: bold;
            text-align: center;
            flex: 1;
            min-width: 200px;
        }
        .btn:hover {
            background-color: #4A111D;
        }
        footer {
            margin-top: 50px;
            font-size: 0.9rem;
            opacity: 0.8;
            border-top: 1px solid var(--vino);
            padding-top: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>El peso de los que quedan</h1>
            <p class="subtitle">Radiografía territorial y estructural del cambio demográfico en Cuba.</p>
            <p>Cuba abrió 2026 con <strong>9 436 440 personas</strong>, pero la cifra esconde una realidad desigual. Mientras la población envejece, los territorios se vacían y los jóvenes migran. Esta es la radiografía de un país que cambia de estructura.</p>
        </header>

        <section>
            <h2>1. La matemática de la dependencia</h2>
            <p>Por cada 100 adultos en edad laboral, hay 70 niños y ancianos que dependen de ellos. El envejecimiento y la caída de la natalidad han invertido la pirámide. La definición oficial de la Relación de Dependencia de la Edad (RDE) nos muestra la presión real sobre los recursos laborales.</p>
            <div class="card">
                <img src="grupos.png" alt="Gráfico de barras: Grupos de edad en Cuba 2025">
            </div>
            <p class="quote">«Garantizar calidad de vida para nuestros jóvenes, para nuestras niñas, adolescentes y juventudes, porque si no garantizamos eso estamos lastrando el futuro» (Matilde Molina Cintra, CEDEM).</p>
        </section>

        <section>
            <h2>2. El mapa de la ausencia</h2>
            <p>No todas las provincias pierden igual. La Habana concentra la mayor pérdida absoluta de habitantes en los últimos cinco años, pero provincias como Holguín y Villa Clara muestran cómo el interior del país se queda sin su fuerza joven. El saldo migratorio y la baja natalidad golpean de forma heterogénea.</p>
            <div class="card">
                <img src="provincias.png" alt="Gráfico de columnas: Pérdida de población por provincia 2020-2025">
            </div>
            <p>El país perdió casi 1,75 millones de habitantes entre 2020 y 2025. La pregunta para los decisores locales no es solo cuántos quedan, sino quiénes son y qué edades tienen.</p>
        </section>

        <section>
            <h2>3. Juventud que se va, vejez que llega</h2>
            <p>El grupo de 30 a 34 años es el más numeroso, pero también el más propenso a migrar: al cierre de 2024, el 50% de las personas que salieron del país eran menores de 35 años. Mientras, el bloque de mayores de 60 años no deja de crecer. El relevo generacional está en duda.</p>
            <div class="card">
                <img src="evolucion.png" alt="Gráfico de líneas: Evolución de la población 2021-2025">
            </div>
            <p class="quote">«El derecho no sea solamente a migrar, sino el derecho a no tener que hacerlo» (Antonio Aja Díaz, CEDEM).</p>
        </section>

        <div class="buttons">
            <a href="https://youtu.be/2H13I_q6qdw?si=ZffXgCRjOYCly87d" target="_blank" class="btn">🎧 Escuchar el pódcast «47,1»</a>
            <a href="https://www.instagram.com/p/DginNl5Gy2G/?img_index=2&bqrl=ZGM5OGE0OWZmd2Ns" target="_blank" class="btn">📱 Ver el post de Instagram</a>
        </div>

        <footer>
            <p><strong>Fuentes:</strong> Anuario Estadístico de Cuba 2025 (ONEI, Edición 2026) y declaraciones del CEDEM publicadas en Granma (11 de julio de 2026).</p>
            <p>Producto comunicativo transmedia — Comunicación en Ciencia de Datos, 2026.</p>
        </footer>
    </div>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("¡Página web generada con éxito! Abre index.html en tu navegador.")
