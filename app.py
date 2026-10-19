from flask import Flask, render_template, request, send_file, jsonify
import yt_dlp
import os
import tempfile
import shutil
import glob

app = Flask(__name__)

# Cookies de sesión de Instagram (formato Netscape cookies.txt), cargadas
# desde una variable de entorno para evitar que Instagram bloquee las
# descargas anónimas con "empty media response".
_COOKIES_FILE = None
_cookies_contenido = os.environ.get('INSTAGRAM_COOKIES')
if _cookies_contenido:
    _cookies_tmp = tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False)
    _cookies_tmp.write(_cookies_contenido)
    _cookies_tmp.close()
    _COOKIES_FILE = _cookies_tmp.name

def descargar_publicacion(url, carpeta_destino):
    """
    Descarga un reel o publicación de Instagram usando yt-dlp
    """
    try:
        # Configuración de yt-dlp
        ydl_opts = {
            'format': 'best',
            'outtmpl': os.path.join(carpeta_destino, '%(id)s.%(ext)s'),
            'quiet': True,
            'no_warnings': True,
            'extract_flat': False,
        }
        if _COOKIES_FILE:
            ydl_opts['cookiefile'] = _COOKIES_FILE

        # Descargar usando yt-dlp
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)

            # Buscar el archivo descargado
            archivos = []
            for archivo in os.listdir(carpeta_destino):
                ruta_completa = os.path.join(carpeta_destino, archivo)
                if os.path.isfile(ruta_completa):
                    archivos.append(ruta_completa)

            # Filtrar solo videos e imágenes
            archivos_media = [f for f in archivos if f.endswith(('.mp4', '.jpg', '.jpeg', '.png', '.webp'))]

            if archivos_media:
                return archivos_media[0], None
            else:
                return None, "No se encontró el archivo descargado"

    except Exception as e:
        return None, str(e)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/descargar', methods=['POST'])
def descargar():
    try:
        data = request.get_json()
        url = data.get('url', '').strip()

        if not url:
            return jsonify({'error': 'No se proporcionó ninguna URL'}), 400

        # Crear carpeta temporal
        temp_dir = tempfile.mkdtemp()

        try:
            # Descargar el archivo
            archivo, error = descargar_publicacion(url, temp_dir)

            if error:
                shutil.rmtree(temp_dir)
                return jsonify({'error': error}), 400

            if not archivo:
                shutil.rmtree(temp_dir)
                return jsonify({'error': 'No se pudo descargar el archivo'}), 400

            # Obtener el nombre del archivo
            nombre_archivo = os.path.basename(archivo)

            # Enviar el archivo
            return send_file(
                archivo,
                as_attachment=True,
                download_name=nombre_archivo,
                mimetype='application/octet-stream'
            )

        except Exception as e:
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir)
            return jsonify({'error': f'Error al procesar: {str(e)}'}), 500

    except Exception as e:
        return jsonify({'error': f'Error del servidor: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
