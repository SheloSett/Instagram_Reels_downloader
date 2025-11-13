# Descargador de Instagram

Script en Python para descargar reels y publicaciones de Instagram.

## Instalación

1. Asegúrate de tener Python 3.7 o superior instalado
2. Instala las dependencias:

```bash
pip install -r requirements.txt
```

## Uso

Ejecuta el script:

```bash
python instagram_downloader.py
```

El script te pedirá:
1. La URL del reel o publicación de Instagram
2. (Opcional) La carpeta donde guardar los archivos descargados

## Formatos de URL soportados

- `https://www.instagram.com/p/XXXXXXXXX/`
- `https://www.instagram.com/reel/XXXXXXXXX/`
- `https://instagram.com/p/XXXXXXXXX/`
- URLs con nombres de usuario también funcionan

## Ejemplo

```
📎 Ingresa la URL del reel o publicación de Instagram: https://www.instagram.com/reel/ABC123/
📁 Carpeta de destino (Enter para usar 'descargas'): mis_videos

📥 Descargando publicación con código: ABC123
✅ ¡Descarga completada exitosamente!
📁 Archivos guardados en: C:\Users\shelo\Desktop\COSAS SHELO\desc_insta\mis_videos
```

## Notas

- Los archivos se guardan por defecto en la carpeta `descargas`
- Si la publicación contiene múltiples imágenes/videos, se descargarán todos
- No requiere inicio de sesión para contenido público
