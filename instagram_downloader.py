import instaloader
import re
import os
from pathlib import Path

def extraer_shortcode(url):
    """
    Extrae el shortcode de una URL de Instagram
    Funciona con URLs de posts, reels, etc.
    """
    # Patrones comunes de URLs de Instagram
    patrones = [
        r'instagram\.com/(?:p|reel|tv)/([A-Za-z0-9_-]+)',
        r'instagram\.com/[^/]+/(?:p|reel|tv)/([A-Za-z0-9_-]+)',
    ]

    for patron in patrones:
        match = re.search(patron, url)
        if match:
            return match.group(1)

    return None

def descargar_publicacion(url, carpeta_destino="descargas"):
    """
    Descarga un reel o publicación de Instagram
    """
    # Crear carpeta de destino si no existe
    Path(carpeta_destino).mkdir(parents=True, exist_ok=True)

    # Crear instancia de Instaloader
    L = instaloader.Instaloader(
        download_videos=True,
        download_video_thumbnails=False,
        download_comments=False,
        save_metadata=False,
        compress_json=False,
        post_metadata_txt_pattern="",  # No guardar archivo .txt
        dirname_pattern=carpeta_destino
    )

    # Extraer shortcode de la URL
    shortcode = extraer_shortcode(url)

    if not shortcode:
        print("❌ Error: No se pudo extraer el código de la URL.")
        print("Asegúrate de que la URL sea válida.")
        return False

    try:
        print(f"📥 Descargando publicación con código: {shortcode}")

        # Obtener el post usando el shortcode
        post = instaloader.Post.from_shortcode(L.context, shortcode)

        # Descargar el post
        L.download_post(post, target=carpeta_destino)

        print(f"✅ ¡Descarga completada exitosamente!")
        print(f"📁 Archivos guardados en: {os.path.abspath(carpeta_destino)}")
        return True

    except instaloader.exceptions.InstaloaderException as e:
        print(f"❌ Error al descargar: {e}")
        return False
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return False

def main():
    print("=" * 60)
    print("🎬 DESCARGADOR DE INSTAGRAM - Reels y Publicaciones")
    print("=" * 60)
    print()

    # Solicitar URL al usuario
    url = input("📎 Ingresa la URL del reel o publicación de Instagram: ").strip()

    if not url:
        print("❌ No ingresaste ninguna URL.")
        return

    # Opcionalmente, permitir cambiar la carpeta de destino
    carpeta = input("📁 Carpeta de destino (Enter para usar 'descargas'): ").strip()
    if not carpeta:
        carpeta = "descargas"

    print()
    descargar_publicacion(url, carpeta)
    print()

if __name__ == "__main__":
    main()
